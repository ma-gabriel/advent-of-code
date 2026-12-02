
program = str()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if (len(line) == 0):
            continue
        program += line

path = 'roygbv' * len(program)
idx = 0
for letter in program:
    idx += 1 + path[idx + 1:].find(letter)
print(idx)
