
entry = dict()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        tmp = line.split(':')
        if tmp[0] == "Seed": entry[tmp[0]] = tmp[-1][1:]
        else: entry[tmp[0]] = int(tmp[-1])

index = 0
while len(entry["Seed"]) < entry["Password start"] + entry["Password length"]:
    entry["Seed"] += entry["Seed"][index : 2 * index + 1][::-1]
    index += 1

print(entry["Seed"][entry["Password start"] - 1: entry["Password start"] - 1 + entry["Password length"]])
