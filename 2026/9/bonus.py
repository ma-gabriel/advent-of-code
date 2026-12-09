import sys
sys.setrecursionlimit(1000000)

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

print("takes 3 minutes on my machine to run the solution, i can't optimize it significantly,")
print("lost enough time on it, don't even want to make the code cleaner")

count = sum([char != '#' for line in board for char in line])

blocked_above = ('#', 'L', '-', 'J')
blocked_below = ('#', 'F', '-', '7')
blocked_right = ('#', 'F', '|', 'L')
blocked_left = ('#', '7', '|', 'J')

path_above = ('F', '|', '7')
path_below = ('J', '|', 'L')
path_right = ('J', '-', '7')
path_left = ('F', '-', 'L')

possible_above = path_above + ('.', )
possible_below = path_below + ('.', )
possible_right = path_right + ('.', )
possible_left = path_left + ('.', )

def basic_checks():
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

def no_loop(x, y):
    went_already = []
    def no_loop_back(x, y):
        if (x, y) in went_already:
            return len(went_already) >= count
        went_already.append((x, y))
        if board[y][x] == "F":
            if "." in (board[y][x + 1], board[y + 1][x]):
                return True
            return no_loop_back(x + 1, y) or no_loop_back(x, y + 1)
        if board[y][x] == "7":
            if "." in (board[y][x - 1], board[y + 1][x]):
                return True
            return no_loop_back(x - 1, y) or no_loop_back(x, y + 1)
        if board[y][x] == "J":
            if "." in (board[y][x - 1], board[y - 1][x]):
                return True
            return no_loop_back(x - 1, y) or no_loop_back(x, y - 1)
        if board[y][x] == "L":
            if "." in (board[y][x + 1], board[y - 1][x]):
                return True
            return no_loop_back(x + 1, y) or no_loop_back(x, y - 1)
        if board[y][x] == "-":
            if "." in (board[y][x + 1], board[y][x - 1]):
                return True
            return no_loop_back(x + 1, y) or no_loop_back(x - 1, y)
        if board[y][x] == "|":
            if "." in (board[y + 1][x], board[y - 1][x]):
                return True
            return no_loop_back(x, y + 1) or no_loop_back(x, y - 1)
        return False
    return no_loop_back(x, y)

def dot_backtrack(x, y):
    if board[y][x] != '.':
        return True 
    res = False
    above = board[y - 1][x]
    below = board[y + 1][x]
    left = board[y][x - 1]
    right = board[y][x + 1]
    if (x, y) not in dot_possibility:
        dot_possibility[(x, y)] = set()
    if above in possible_above and below in possible_below \
            and left not in path_left and right not in path_right:
        board[y][x] = '|'
        if dot_backtrack(x - 1, y) and dot_backtrack(x + 1, y) and dot_backtrack(x, y - 1) and dot_backtrack(x, y + 1):
            if no_loop(x, y):
                dot_possibility[(x, y)].add(board[y][x])
                res = True
    if left in possible_left and right in possible_right \
            and above not in path_above and below not in path_below:
        board[y][x] = '-'
        if dot_backtrack(x - 1, y) and dot_backtrack(x + 1, y) and dot_backtrack(x, y - 1) and dot_backtrack(x, y + 1):
            if no_loop(x, y):
                dot_possibility[(x, y)].add(board[y][x])
                res = True
    if above in possible_above and right in possible_right \
            and left not in path_left and below not in path_below:
        board[y][x] = 'L'
        if dot_backtrack(x - 1, y) and dot_backtrack(x + 1, y) and dot_backtrack(x, y - 1) and dot_backtrack(x, y + 1):
            if no_loop(x, y):
                dot_possibility[(x, y)].add(board[y][x])
                res = True
    if below in possible_below and right in possible_right \
            and left not in path_left and above not in path_above:
        board[y][x] = 'F'
        if dot_backtrack(x - 1, y) and dot_backtrack(x + 1, y) and dot_backtrack(x, y - 1) and dot_backtrack(x, y + 1):
            if no_loop(x, y):
                dot_possibility[(x, y)].add(board[y][x])
                res = True
    if below in possible_below and left in possible_left \
            and right not in path_right and above not in path_above:
        board[y][x] = '7'
        if dot_backtrack(x - 1, y) and dot_backtrack(x + 1, y) and dot_backtrack(x, y - 1) and dot_backtrack(x, y + 1):
            if no_loop(x, y):
                dot_possibility[(x, y)].add(board[y][x])
                res = True
    if above in possible_above and left in possible_left \
            and right not in path_right and below not in path_below:
        board[y][x] = 'J'
        if dot_backtrack(x - 1, y) and dot_backtrack(x + 1, y) and dot_backtrack(x, y - 1) and dot_backtrack(x, y + 1):
            if no_loop(x, y):
                dot_possibility[(x, y)].add(board[y][x])
                res = True
    board[y][x] = '.'
    return res 

def find_dot_puddle(x, y):
    if board[y][x] != '.': return
    if (x, y) in that_puddle: return
    that_puddle.append((x, y))
    find_dot_puddle(x, y - 1)
    find_dot_puddle(x, y + 1)
    find_dot_puddle(x + 1, y)
    find_dot_puddle(x - 1, y)

basic_checks()

for _ in range(4):
    dot_possibility = dict()
    for y, line in enumerate(board):
        for x, char in enumerate(line):
            if char != '.' or (x, y) in dot_possibility:
                continue
            that_puddle = list()
            find_dot_puddle(x, y)
            dot_backtrack(x, y)

    copy = list(dot_possibility.items())
    for key, val in copy:
        if len(val) == 1:
            x, y = key
            board[y][x] = min(val)
            del dot_possibility[key]
    basic_checks()

already = []
def backtract(x, y):
    if len(already) >= count: return True
    if (x, y) in already: return False
    already.append((x, y))

    if x >= len(board[0]) or y >= len(board):
        already.remove((x, y))
        return False

    if board[y][x] == '#':
        already.remove((x, y))
        return False

    if board[y][x] != '.':
        if board[y][x] in path_above:
            if backtract(x, y + 1): return True
        if board[y][x] in path_below:
            if backtract(x, y - 1): return True
        if board[y][x] in path_right:
            if backtract(x - 1, y): return True
        if board[y][x] in path_left:
            if backtract(x + 1, y): return True
        already.remove((x, y))
        return False

    
    # here board[y][x] is a '.' because of above

    if board[y - 1][x] in possible_above and board[y + 1][x] in possible_below \
            and board[y][x - 1] not in path_left and board[y][x + 1] not in path_right \
            and '|' in dot_possibility[(x, y)]:
        board[y][x] = '|'
        if backtract(x, y - 1): return True
        if backtract(x, y + 1): return True
    if board[y][x - 1] in possible_left and board[y][x + 1] in possible_right \
            and board[y - 1][x] not in path_above and board[y + 1][x] not in path_below \
            and '-' in dot_possibility[(x, y)]:
        board[y][x] = '-'
        if backtract(x - 1, y): return True
        if backtract(x + 1, y): return True
    if board[y - 1][x] in possible_above and board[y][x + 1] in possible_right \
            and board[y][x - 1] not in path_left and board[y + 1][x] not in path_below \
            and 'L' in dot_possibility[(x, y)]:
        board[y][x] = 'L'
        if backtract(x, y - 1): return True
        if backtract(x + 1, y): return True
    if board[y + 1][x] in possible_below and board[y][x + 1] in possible_right \
            and board[y][x - 1] not in path_left and board[y - 1][x] not in path_above \
            and 'F' in dot_possibility[(x, y)]:
        board[y][x] = 'F'
        if backtract(x, y + 1): return True
        if backtract(x + 1, y): return True
    if board[y + 1][x] in possible_below and board[y][x - 1] in possible_left \
            and board[y][x + 1] not in path_right and board[y - 1][x] not in path_above \
            and '7' in dot_possibility[(x, y)]:
        board[y][x] = '7'
        if backtract(x, y + 1): return True
        if backtract(x - 1, y): return True
    if board[y - 1][x] in possible_above and board[y][x - 1] in possible_left \
            and board[y][x + 1] not in path_right and board[y + 1][x] not in path_below \
            and 'J' in dot_possibility[(x, y)]:
        board[y][x] = 'J'
        if backtract(x, y - 1): return True
        if backtract(x - 1, y): return True
    board[y][x] = '.'
    already.remove((x, y))
    return False

backtract(1, 1)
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
