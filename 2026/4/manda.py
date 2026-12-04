
codes = list()
with open("entry.txt") as my_file:
    digits = dict();
    for line in my_file:
        if line[-1] == '\n':
            line = line[:-1]
        if len(line) == 0:
            continue
        codes.append(line)

def split_size(s, n):
    return [s[i:i+n] for i in range(0, len(s), n)]

# logic explained below

res = 0
for code in codes:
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
            res += n
            break

# yeah so the code above basically test for an instruction of size n
# split the bar codes in chuncks the same size as the instruction
# and then try for each chunck, for each letter (index i)

# the for else are weird python syntax that just means "if exited naturally"
# aka not from a break
# meaning (for my code) if the pattern matched every time in the chunck
# we go continue and try another chunck, and if it worked every time
# we append the len of the instruction (aka n) and 
# we break to try a new barcode

print(res) 
