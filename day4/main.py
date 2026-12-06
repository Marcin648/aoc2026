
# Star 1
barcodes = open("input.txt", "r").read().splitlines()
#barcodes = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

def barcode_match(a: str, b: str):
    size = max(len(a), len(b))
    for i in range(size):
        a_value = a[i % len(a)]
        b_value = b[i % len(b)]
        if a_value != b_value and a_value != "?" and b_value != "?":
            return False

    return True

def str_chunk(a: str, size):
    return [a[0 + i:size + i] for i in range(0, len(a), size)]

def barcode_merge(a: str, b: str):
    size = max(len(a), len(b))
    a = a.ljust(size, "?")
    b = b.ljust(size, "?")
    output = ""
    for i in range(size):
        a_value = a[i % len(a)]
        b_value = b[i % len(b)]
        if a_value == "?" and b_value != "?":
            output += b_value
        elif b_value == "?" and a_value != "?":
            output += a_value
        elif a_value == b_value:
            output += a_value
        else:
            return None
    return output

def barcode_merge_patterns(patterns: list[str]):
    output = patterns[0]
    for pattern in patterns:
        output = barcode_merge(output, pattern)
        if not output:
            return None
    return output

def barcode_min_instruction(bar):
    size = len(bar)
    for i in range(1, size):
        patterns = str_chunk(bar, i)
        pattern = barcode_merge_patterns(patterns)
        if pattern:
            return pattern

    return None


total = 0
for bar in barcodes:
    instruction = barcode_min_instruction(bar) or bar
    total += len(instruction)
    print("%s -> %s" % (instruction, len(instruction)))

print(total)

# Star2

# barcodes = [
#     "rro??",
#     "?g",
#     "?g???",
#     "??r?????",
#     "??g?",
#     "??",
#     "yy?v?o",
#     "???v",
#     "b?g??",
#     "?y??v?or",
#     "????r?o",
#     "??",
#     "?????",
#     "?r??v?r",
# ]

bar = "".join(barcodes)
instruction = barcode_min_instruction(bar) or bar
print("%s -> %s" % (instruction, len(instruction)))

pass