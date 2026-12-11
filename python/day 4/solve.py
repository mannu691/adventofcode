def calc(line):
    for p in range(1, len(line) + 1):
        seen = {}
        if all(seen.setdefault(i % p, c) == c for i, c in enumerate(line) if c != "?"):
            return p
    return -1


inp = open("in").read().strip()
lines = open("in").read().split()
line = inp.replace("\n", "")
print("part 1 :",sum(calc(l) for l in lines))
print("part 2 :",calc(line))