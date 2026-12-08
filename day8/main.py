
seed = "abcde"
pw_start = 60
pw_len = 8

# I do similar challenge before so I know the backtracking is the way.
# The trick is that the string grows in know length steps, so we can backtrack position up to the letter in seed.

# Calc the step number and length of string for a position
def backtrack_steps(seed, pos):
    step = 0
    str_len = len(seed)
    while str_len < pos:
        step += 1
        str_len += step

    return step, str_len

def backtrack_letter(seed, pos):
    while pos > len(seed):
        step, str_len = backtrack_steps(seed, pos)
        prev_len = str_len - step # string length grow always by the step number
        pos = 2 * step - (pos - prev_len) # position in preview step

    return seed[pos - 1]

# Star 1
password = "".join([backtrack_letter(seed, pw_start + i) for i in range(pw_len)])
print(password)

# Star 2
pw_start += 100000000000000 # I was ready for this shit! :>
password = "".join([backtrack_letter(seed, pw_start + i) for i in range(pw_len)])
print(password)

pass