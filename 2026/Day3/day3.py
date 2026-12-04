with open("day3_input.txt", "r") as file:
    grid = [line.strip() for line in file.readlines()]

# PART 1
def getNextTrees(j, line):
    trees = []
    for i, tile in enumerate(line):
        if tile == "#" and i > j:
            trees.append(i)
    return trees

square_count = 0
for i, line in enumerate(grid):
    for j, tile in enumerate(line):
        if tile != "#":
            continue

        next_trees = getNextTrees(j, line)
        for tree in next_trees:
            distance = tree - j 
            if i+distance < len(grid) and grid[i+distance][tree] == "#" and grid[i+distance][j] == "#":
                square_count += 1

print(f"PART 1 SQUARE COUNT: {square_count}")


