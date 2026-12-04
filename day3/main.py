

# forest = [
#     "#.###",
#     ".##.#",
#     "##.##",
#     ".#.#.",
#     ".##.#",
# ]

# forest = [
#     ".##..",
#     ".##.#",
#     ".....",
#     "#.##.",
#     "..##.",
# ]

# forest = [
#     "#.#.#",
#     ".....",
#     "#.#.#",
#     ".....",
#     "#.#.#",
# ]

# forest = [
#     "..#....",
#     "....#..",
#     ".#....#",
#     "...#...",
#     "#....#.",
#     "..#....",
#     "....#..",
# ]

# forest = [
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
# ]


# Star 1
forest = open("input.txt", "r").read().splitlines()
forest_size = (len(forest[0]), len(forest))

def forest_slice(forest, v1: tuple[int, int], v2: tuple[int, int]):
    return [tree_line[v1[0]:v2[0]] for tree_line in forest[v1[1]:v2[1]]]

def forest_corners(forest):
    size = (len(forest[0]), len(forest))
    a = forest[0][0]
    b = forest[size[0]-1][0]
    c = forest[0][size[1]-1]
    d = forest[size[0]-1][size[1]-1]
    return a + b + c + d

def forest_slice_walk(forest, size: tuple[int, int]):
    forest_size = (len(forest[0]), len(forest))
    for y in range(forest_size[1] - size[1] + 1):
        for x in range(forest_size[0] - size[0] + 1):
            yield forest_slice(forest, (x, y), (x + size[0], y + size[1]))

counter = 0
for size in range(2, max(forest_size) + 1):
    for slice in forest_slice_walk(forest, (size, size)):
        if forest_corners(slice) == "####":
            counter += 1
        pass

print(counter)


# Star 2

def forest_corners2(forest, r):
    size = (len(forest[0]), len(forest))
    a = forest[r][0]
    b = forest[size[0]-1][r]
    c = forest[0][size[1]-1-r]
    d = forest[size[0]-1-r][size[1]-1]
    return a + b + c + d

counter = 0
for size in range(2, max(forest_size) + 1):
    for slice in forest_slice_walk(forest, (size, size)):
        for rotation in range(size - 1):
            if forest_corners2(slice, rotation) == "####":
                counter += 1
        pass

print(counter)

pass