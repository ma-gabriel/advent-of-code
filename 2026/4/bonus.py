
code = str()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        code += line

def split_size(s, n):
    return [s[i:i+n] for i in range(0, len(s), n)]

# same as manda.py but with one huge barcode instead

for n in range(1, len(code) + 1):
    chuncks = split_size(code, n)
    instruction = ['?'] * n
    for pattern in chuncks:
        for i in range(n):
            if i >= len(pattern): continue
            if instruction[i] == '?': instruction[i] = pattern[i]
            if pattern[i] == '?': continue
            if pattern[i] == instruction[i]: continue
            break
        else: continue
        break
    else:
        print(n)
        break

