
import re
from collections import deque

#buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
buttons = open("input.txt", "r").readline().strip()
buttons = buttons.split()

class Microwave:
    def __init__(self, init="0", display_size=None):
        self.value = init
        self.display_size = display_size
        pass

    def apply(self, value):
        if not self.display_size or len(value) <= self.display_size:
            self.value = value

    def command_int(self, value):
        self.apply(self.value + value if self.value != "0" else value)
        pass

    def command_mul(self, value):
        self.apply(str(int(self.value) * int(value)))
        pass

    def command_div(self, value):
        self.apply(str(int(self.value) // int(value)))
        pass

    def command_rep(self, a, b):
        self.apply(self.value.replace(a, b))

    def command_oct(self):
        self.apply(oct(int(self.value))[2:])
        pass

    def command_bksp(self):
        self.apply(self.value[:-1] if len(self.value) > 1 else "0")

    def execute(self, input_command):
        pattern_table = {
            r"\[(\d)\]": self.command_int,
            r"\[\*(\d+)\]": self.command_mul,
            r"\[\/(\d+)\]": self.command_div,
            r"\[(\d)->(\d)\]": self.command_rep,
            r"\[oct\]": self.command_oct,
            r"\[bksp\]": self.command_bksp,

        }

        for pattern in pattern_table:
            command = pattern_table[pattern]
            match = re.match(pattern, input_command)
            if match:
                command(*match.groups())
                return

        raise ValueError("Unknown command")

    def clear(self):
        self.value = "0"

# microwave = Microwave()
# for command in buttons:
#     microwave.execute(command)
#     print(f"{command} -> {microwave.value}")

microwave = Microwave()
max_presses = 3
results = set()

buttons.insert(0, None)
for i in range(len(buttons) ** max_presses):
    commands = [
        buttons[(i // len(buttons)**0) % len(buttons)],
        buttons[(i // len(buttons)**1) % len(buttons)],
        buttons[(i // len(buttons)**2) % len(buttons)],
    ]

    microwave.clear()
    for command in commands:
        if command is None:
            break
        microwave.execute(command)

    results.add(int(microwave.value))
    #print(f"{command} -> {microwave.value}")
        

print(f"Sum of all of possible numbers: {sum(results)}")

# Star 2
microwave = Microwave(display_size=4)
results = set()

queue = deque(["0"])
while len(queue) > 0:
    current = queue.popleft()
    for button in buttons:
        if not button:
            continue
        microwave.clear()
        microwave.value = current
        microwave.execute(button)
        if int(microwave.value) not in results:
            queue.append(microwave.value)
            results.add(int(microwave.value))

print(f"Sum of all of possible numbers: {sum(results)}")

pass