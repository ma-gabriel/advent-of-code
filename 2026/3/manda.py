
grid = list()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        grid.append(line)

res = 0
for i, line in enumerate(grid):
    for j, char in enumerate(line):
        if char != '#': continue
        for x in range(1, min(len(grid) - i, len(line) - j)):
            if  grid[i + x][j] == '#' \
                and grid[i][j + x] == '#' \
                and grid[i + x][j + x] == '#':
                        res += 1
print(res)
