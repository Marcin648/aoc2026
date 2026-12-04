def most_frequent(numbers, n=3, reverse=False):
    counter = {}
    for number in numbers:
        counter[number] = counter.get(number, 0) + 1
    sorted_counter = dict(sorted(counter.items(), key=lambda item: item[1], reverse=not reverse))
    return list(sorted_counter.items())[:n]


file = open("input.txt", "r")
numbers = [int(line.strip()) for line in file]

# Star 1
answer = 1
for number, count in most_frequent(numbers, n=3):
    answer *= number
print(answer)

# Star 2
answer = 1
for number, count in most_frequent(numbers, n=3, reverse=True):
    answer *= number
print(answer)