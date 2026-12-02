
res = 1

with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if (len(line) == 0):
            continue
        number = int(line)
        if number in digits:
            digits[number] += 1
        else:
            digits[number] = 0
for _ in range(3):
    idx = min(digits, key=digits.get)
    res *= idx
    del digits[idx]

print(res)
