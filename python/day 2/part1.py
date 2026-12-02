N = len("roygbv")
mep = {k: i for i, k in enumerate("roygbv")}
program = [mep[i] for i in open("in").read().strip()]
cur = 0
total = 0
for d in program:
    total += (d - cur) % N if d != cur else N
    cur = d
print(total)
