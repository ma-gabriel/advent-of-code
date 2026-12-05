
entry = str()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        entry += line

buttons = [val[1:-1] if val[0] == '[' and val[-1] == ']' else val for val in entry.split()]
res = {0}
while True:
    next_step = set(res)
    for button in buttons:
        for start in res:
            if button == 'oct':
                tmp = oct(start)[2:]
                if len(tmp) > 4: continue
                next_step.add(int(tmp))
            elif button == 'bksp':
                next_step.add(start // 10)
            elif '->' in button:
                src, dest = button.split('->')
                next_step.add(int(str(start).replace(src, dest)))
            elif button.startswith('/'):
                next_step.add(start // int(button[1:]))
            elif button.startswith('*'):
                tmp = start * int(button[1:])
                if len(str(tmp)) > 4: continue
                next_step.add(tmp)
            else :
                if len(str(start)) > 3: continue
                next_step.add(int(str(start) + button))
    if len(next_step.difference(res)) == 0:
        break
    res = next_step

# res is a set(), meaning a value can't exist twice
# that's why i don't have to check that myself 
# (and it keeps the complexity low)

print(sum(res))

