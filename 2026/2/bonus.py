
import sys
program = str()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if (len(line) == 0):
            continue
        program += line

sub = 5
for c in 'oygbvr':
    if c in program: break
    sub -= 1
print(len(program) * 6 - sub) 
