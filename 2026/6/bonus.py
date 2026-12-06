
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


known_coordinates = dict()
target = 2026
if len(entry) > 1000:
    known_coordinates[1] = (47, 30)
    known_coordinates[2] = (29, 59)
    known_coordinates[3] = (56, 35)
else:
    target = 9
    print("searching for 9")
    known_coordinates[1] = (11, 20)
    known_coordinates[2] = (10, 22)
    known_coordinates[3] = (12, 20)

# explainations are below, above the final print

def find_coo(target):
    res = set()
    arbitrary = list(every_dists[target].items())[0]
    dist = arbitrary[1]
    for n in range(dist + 1):
        for d in range(4):
            estimate = list(known_coordinates[arbitrary[0]])
            estimate[0] += n * (-1 if d // 2 else 1) 
            estimate[1] += (dist - n) * (-1 if d % 2 else 1)

            if all (1 if abs(val[0] - estimate[0]) + abs(val[1] - estimate[1]) == every_dists[target][key] else 0 for key, val in known_coordinates.items()):
                res.add(tuple(estimate))
    return res

# i use found_coordinates instead of known_coordinates
# so that it does not find the distance with lamps we already knew from
# previous loop iteration

found_coordinates = dict(known_coordinates)
every_dists = dict()
for val in entry: every_dists[val] = dict()

while target not in known_coordinates:
    for known in found_coordinates:
        every_dists[known][known] = 0
        wave = [known]
        while wave: 
            added = []
            for lamp in wave:
                for neighbour in entry[lamp]:
                    if known in every_dists[neighbour]: continue
                    every_dists[neighbour][known] = every_dists[lamp][known] + 1
                    added.append(neighbour)
            wave = added

    found_coordinates = dict()
    for lamp in every_dists:
        if lamp not in known_coordinates:
            res = find_coo(lamp)
            if len(res) == 1:
                found_coordinates[lamp] = min(res)
    known_coordinates |= found_coordinates

# it checks every lamp's distance with
# the distance with every lamp that we know the coordinates of

# it allow us to find where some new lamps are placed
# then we do it again until 2026 (var target) is found

print(*known_coordinates[target], sep=",")
