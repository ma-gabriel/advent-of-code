
board = list()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        board.append(list(line))

board = [["#"] * len(board[0])] + board + [["#"] * len(board[0])]
for i, line in enumerate(board):
    board[i] = ["#"] + line + ["#"]

blocked_above = ('#', 'L', '-', 'J')
blocked_below = ('#', 'F', '-', '7')
blocked_right = ('#', 'F', '|', 'L')
blocked_left = ('#', '7', '|', 'J')


path_above = ('F', '|', '7')
path_below = ('J', '|', 'L')
path_right = ('J', '-', '7')
path_left = ('F', '-', 'L')

changes = True
while changes:
    changes = False
    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] != '.': continue
            if board[y - 1][x] in blocked_above and board[y][x - 1] in blocked_left or \
                    board[y + 1][x] in path_below and board[y][x + 1] in path_right:
                board[y][x] = 'F'
                changes = True
                continue
            if board[y + 1][x] in blocked_below and board[y][x - 1] in blocked_left or \
                board[y - 1][x] in path_above and board[y][x + 1] in path_right:
                board[y][x] = 'L'
                changes = True
                continue
            if board[y - 1][x] in blocked_above and board[y][x + 1] in blocked_right or \
                    board[y + 1][x] in path_below and board[y][x - 1] in path_left:
                board[y][x] = '7'
                changes = True
                continue
            if board[y + 1][x] in blocked_below and board[y][x + 1] in blocked_right or \
                    board[y - 1][x] in path_above and board[y][x - 1] in path_left:
                board[y][x] = 'J'
                changes = True
                continue
            if board[y - 1][x] in blocked_above and board[y + 1][x] in blocked_below or \
                    board[y][x - 1] in path_left and board[y][x + 1] in path_right:
                board[y][x] = '-'
                changes = True
                continue
            if board[y][x - 1] in blocked_left and board[y][x + 1] in blocked_right or \
                    board[y - 1][x] in path_above and board[y + 1][x] in path_below:
                board[y][x] = '|'
                changes = True
                continue


board.pop(0)
board.pop(-1)
for y in range(len(board)):
    board[y].pop(0)
    board[y].pop(-1)

base = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
res = 0
for y, line in enumerate(board):
    for x, char in enumerate(line):
        if char in ('.', '#'): continue
        res += (1 + y + x * 1000) * base[char]

print(res)
