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

# AST parser
# Why I have a feeling that Star 2 will be the same thing, but in reverse? 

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

class ExpressionAssign(Expression):
    def exec(self, vars: dict):
        if not isinstance(self.lhs, ExpressionVar):
            raise SyntaxError("Assignment to non-variable")
        vars[self.lhs.value] = self.rhs.exec(vars)
    pass

class ExpressionLt(Expression):
    def exec(self, vars: dict):
        return 1 if self.lhs.exec(vars) < self.rhs.exec(vars) else 0
    pass

class ExpressionGt(Expression):
    def exec(self, vars: dict):
        return 1 if self.lhs.exec(vars) > self.rhs.exec(vars) else 0
    pass

class ExpressionPlus(Expression):
    def exec(self, vars: dict):
        return self.lhs.exec(vars) + self.rhs.exec(vars)
    pass

class ExpressionMinus(Expression):
    def exec(self, vars: dict):
        return self.lhs.exec(vars) - self.rhs.exec(vars)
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



ast = AST()
ast.parse(program)
env = {
    "acc": 2026
}
ast.exec(env)
print(f"acc: {env['acc']}")
pass