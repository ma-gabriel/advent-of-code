
entry = dict()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        parsed = line.split('-')
        parsed_from = int(parsed[0])
        parsed_target = [int(elem) for elem in parsed[1].split(',')]
        for target in parsed_target:
            if parsed_from in entry: entry[parsed_from].append(target)
            else: entry[parsed_from] = [target]
            if target in entry: entry[target].append(parsed_from)
            else: entry[target] = [parsed_from]

# explanations above the final print, at the end

corners = set()
for lamp in entry:
    if len(entry[lamp]) == 2:
        corners.add(lamp)

visited = set(corners)
last_step = set(visited)
next_step = set()
while True:
    for lamp in last_step:
        for dest in entry[lamp]:
            if dest not in visited: next_step.add(dest)
    if len(next_step) == 1:
        break
    visited.update(last_step)
    last_step = next_step
    next_step = set()

# it starts by finding the corners (lamps with 2 connections) and then
# visits every lamps once and breaks the loop when the middle
# is found, aka only one new lamp

# and min(next_step) is used to retrieve a value from a set
# because can't be indexed

print(min(next_step))
