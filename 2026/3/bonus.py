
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
        for x in range(1, len(line) - j):
            for y in range(min(len(grid) - i - x, j + 1)):
                # min(..., j + 1) because j - y can't be negative
                if  grid[i + y][j + x] == '#' \
                    and grid[i + y + x][j + x - y] == '#' \
                    and grid[i + x][j - y] == '#':
                        res += 1
print(res)
