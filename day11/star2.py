import re

program = open("input.txt").read().splitlines()
# program = [
#     "acc = acc + 48 if acc < 460",
#     "acc = 1538 - acc",
#     "acc = 2109 - acc if acc > 1055",
#     "acc = acc + 513",
#     "acc = acc + -8 if acc > 1554",
#     "acc = 3937 - acc",
#     "acc = 4773 - acc if acc > 2385",
#     "acc = acc + 1 if acc > 2380",
#     "acc = 4765 - acc if acc < 2382",
#     "acc = acc + -1 if acc < 2384",
#     "acc = 4769 - acc if acc < 2385",
#     "acc = acc + -359",
# ]

# yes... reverse execution..
# So we start with some value program backwards and end up with list of ranges

# Do not ask how many times i do off by one errors in here.. but finally works

def merge_ranges(ranges: list[tuple[int, int]]):
    merged: list[tuple[int, int]] = []
    for low, high in sorted(ranges):
        if low > high:
            continue
        if not merged or low > merged[-1][1] + 1:
            merged.append((low, high))
        else:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
    return merged

class Expression:
    def __init__(self):
        self.value = None
        self.lhs: Expression | None = None
        self.rhs: Expression | None = None

    @staticmethod
    def parse(line):
        for pattern, expr_type in expressions.items():
            match = re.match(pattern, line)
            if match:
                groups = match.groupdict()
                if "value" in groups: # Unary
                    return expr_type.parse(groups["value"])
                else:
                    expr = expr_type()
                    expr.lhs = Expression.parse(groups["lhs"])
                    expr.rhs = Expression.parse(groups["rhs"])
                    return expr
        raise SyntaxError("Invalid expression")

    def exec(self, vars: dict):
        raise NotImplementedError

class ExpressionIf(Expression):
    def exec(self, vars: dict):
        if self.rhs.exec(vars):
            return self.lhs.exec(vars)
        return None

    def exec_reverse(self, vars: dict):
        target = self.lhs.lhs.value # little cheating but valid for this type of input
        vars_copy = vars.copy()

        self.lhs.exec_reverse(vars_copy)
        ranges_true, _ = self.rhs.exec_reverse(vars_copy) # timeline with condition true
        _, ranges_false = self.rhs.exec_reverse(vars) # timeline with condition false

        vars[target] = merge_ranges(ranges_true + ranges_false)

class ExpressionAssign(Expression):
    def exec(self, vars: dict):
        if not isinstance(self.lhs, ExpressionVar):
            raise SyntaxError("Assignment to non-variable")
        vars[self.lhs.value] = self.rhs.exec(vars)

    def exec_reverse(self, vars: dict):
        if not isinstance(self.lhs, ExpressionVar):
            raise SyntaxError("Assignment to non-variable")

        vars[self.lhs.value] = merge_ranges(self.rhs.exec_reverse(vars))
    pass

class ExpressionLt(Expression):
    def exec(self, vars: dict):
        return 1 if self.lhs.exec(vars) < self.rhs.exec(vars) else 0

    def exec_reverse(self, vars: dict, ):
        ranges = self.lhs.exec_reverse(vars)
        rhs = self.rhs.exec_reverse(vars)
        ranges_true = [(low, min(high, rhs - 1)) for low, high in ranges if low <= min(high, rhs - 1)]
        ranges_false = [(max(low, rhs), high) for low, high in ranges if max(low, rhs) <= high]
        return ranges_true, ranges_false
    pass

class ExpressionGt(Expression):
    def exec(self, vars: dict):
        return 1 if self.lhs.exec(vars) > self.rhs.exec(vars) else 0

    def exec_reverse(self, vars: dict):
        ranges = self.lhs.exec_reverse(vars)
        rhs = self.rhs.exec_reverse(vars)
        ranges_true = [(max(low, rhs + 1), high) for low, high in ranges if max(low, rhs + 1) <= high]
        ranges_false = [(low, min(high, rhs)) for low, high in ranges if low <= min(high, rhs)]
        return ranges_true, ranges_false
    pass

class ExpressionPlus(Expression):
    def exec(self, vars: dict):
        return self.lhs.exec(vars) + self.rhs.exec(vars)

    def exec_reverse(self, vars: dict):
        lhs = self.lhs.exec_reverse(vars)
        rhs = self.rhs.exec_reverse(vars)
        ranges, x = (lhs, rhs) if isinstance(lhs, list) else (rhs, lhs)
        return [(low - x, high - x) for low, high in ranges]
    pass

class ExpressionMinus(Expression):
    def exec(self, vars: dict):
        return self.lhs.exec(vars) - self.rhs.exec(vars)

    def exec_reverse(self, vars: dict):
        lhs = self.lhs.exec_reverse(vars)
        rhs = self.rhs.exec_reverse(vars)
        if isinstance(lhs, list): # sub is not commutative like add
            return [(low + rhs, high + rhs) for low, high in lhs] 
        return [(lhs - high, lhs - low) for low, high in rhs]
    pass


class ExpressionConst(Expression):
    @classmethod
    def parse(cls, value: str):
        expr = cls()
        expr.value = int(value)
        return expr
    pass

    def exec(self, vars: dict):
        return self.value

    def exec_reverse(self, vars: dict):
        return self.value

class ExpressionVar(Expression):
    @classmethod
    def parse(cls, value):
        expr = cls()
        expr.value = value
        return expr
    pass

    def exec(self, vars: dict):
        if self.value not in vars:
            vars[self.value] = 0
        return vars[self.value]

    def exec_reverse(self, vars: dict):
        return vars[self.value]

expressions = {
    r"(?P<lhs>.+) if (?P<rhs>.+)": ExpressionIf,
    r"(?P<lhs>.+) = (?P<rhs>.+)": ExpressionAssign,
    r"(?P<lhs>.+) < (?P<rhs>.+)": ExpressionLt,
    r"(?P<lhs>.+) > (?P<rhs>.+)": ExpressionGt,
    r"(?P<lhs>.+) \+ (?P<rhs>.+)": ExpressionPlus,
    r"(?P<lhs>.+) - (?P<rhs>.+)": ExpressionMinus,
    r"(?P<value>\+?\-?\d+)": ExpressionConst, # Const number
    r"(?P<value>\w+)": ExpressionVar, # Variable
}

class AST:
    def __init__(self,):
        self.program = []

    def parse(self, program):
        self.program = []
        for line in program:
            self.program.append(Expression.parse(line))
        return None

    def exec(self, vars: dict):
        for expr in self.program:
            expr.exec(vars)

    def exec_reverse(self, vars: dict):
        for expr in reversed(self.program):
            expr.exec_reverse(vars)



ast = AST()
ast.parse(program)
env = {
    "acc": 2026
}
ast.exec(env)
print(f"acc: {env['acc']}")

env = {
    "acc": [(2026, 2026)]
}
ast.exec_reverse(env)
print(f"reverse ranges: {env['acc']}")
print(f"reverse count: {sum(high - low + 1 for low, high in env['acc'])}")

pass