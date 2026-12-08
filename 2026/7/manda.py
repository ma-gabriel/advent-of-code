
entry = dict()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        tmp = line.split(' ', 1)
        entry[tmp[0]] = tmp[1]

coos = dict()
while 'SHOVEL' not in coos:
    found = list()
    for location, instruction in entry.items():
        spl = instruction.split()
        if instruction.startswith("is at"):
            coos[location] = tuple(int(val) for val in spl[2].split(','))
            found.append(location)
        elif spl[2] == "from" and spl[3] in coos:
            coos[location] = tuple(coos[spl[3]][i] + int(val) for i, val in enumerate(spl[1].split(',')))
            found.append(location)
        elif spl[1] == "between" and spl[2] in coos and spl[4] in coos:
            coos[location] = ((coos[spl[2]][0] + coos[spl[4]][0]) // 2, (coos[spl[2]][1] + coos[spl[4]][1]) // 2)
    for location in found:
        del entry[location]
print(*coos["SHOVEL"], sep=",")
