from math import ceil, sqrt

inp = open("in").read().splitlines()
seed, pstart, plen = (line.split(":")[1].strip() for line in inp)
pstart, plen = int(pstart), int(plen)
l = len(seed)

known = {}

def find(n):
    if n < len(seed):
        return seed[n]
    j = n - l + 1
    s = ceil((sqrt(1 + 8 * j) - 1) / 2) - 1
    k = n - (l + int((s + 1) * (s) / 2))
    itx = s + (s - k)
    if itx < l:
        return seed[itx]
    elif itx in known:
        return known[itx]
    else:
        res = find(itx)
        known[itx] = res
        return res


pwd = ""
for n in range(pstart - 1, pstart + plen - 1):
    pwd += find(n)
print("part 1:", pwd)

pwd = ""
pstart += 100000000000000
for n in range(pstart - 1, pstart + plen - 1):
    pwd += find(n)
print("part 2:", pwd)
