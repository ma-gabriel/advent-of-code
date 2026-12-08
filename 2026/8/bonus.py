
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

# as always for explanations see at the end


entry["Password start"] += 100000000000000

import math
start = len(entry["Seed"])
for i in range(entry["Password length"]):
    #print("letter number", i, "is at", entry["Password start"] + i, "th place")
    place = entry["Password start"] + i - 1 
    while place >= start: 
        # (N - 1) * N = (N - 0.5 - 0.5)(N - 0.5 + 0.5)
        # (A - B)(A + B) = A**2 - B**2
        # thus (N - 1) * N = (N - 0.5) ** 2 - 0.25

        # in our case (N - 1) * N = place * 2
        # (place + start) * 2  = (N - 0.5) ** 2 - 0.25
        # (place + start) * 2 + 0.25 = (N - 0.5) ** 2
        # ((place + start) * 2 + 0.25) ** 0.5 = N - 0.5
        # ((place + start) * 2 + 0.25) ** 0.5 + 0.5 = N
        # where N is between our upper and lower

        # side note: in python ** 0.5 is square root

        #print("place =>", place)
        n = ((place - start) * 2 + 0.25) ** 0.5 + 0.5
        n = math.floor(n)

        #print(n)
        lower = (n - 1) * n // 2
        upper = (n + 1) * n // 2

        #print(lower, upper)
        #print(n, lower, upper, place, len(entry["Seed"])) 

        place = n + upper - (place - start + 1) - 1 
    #print("place =>", place)
    print(entry["Seed"][place], end="")

# I realised that in the example the len added of the N th step whas (n - 1) * n / 2
# it's the handshaking lemma formula
# So if we want the char at place 60 of the example, we have to find the place on the step 
# where the formula + length of the original password was (5 in the example)
# (10 - 1) * 10 / 2 + 5 = 50 
# (11 - 1) * 11 / 2 + 5 = 60
# the char at place 60 is the last (60 - 60 = 0) added the step 10, so is the same as the one at index 10 (step + 0 = 10)
# again
# (3 - 1) * 3 / 2 + 5 = 8
# (4 - 1) * 4 / 2 + 5 = 11
# the char at place 10 is added at step 3 (11 - 10 = 1) second to last, so is the same as the one at index 4 (step + 1 = 4)
# example:  char at 60 = char at 10 = char at 4 = 'd'

# side note: the formula (n - 1) * n / 2 is reversed in the loop to avoid iteration through billions of n
# and there are "- 1" everywhere in the code because place 60 is 60'th place but index 59 so i had some mix ups

print()


