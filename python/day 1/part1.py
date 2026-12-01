data = open("in").read().splitlines()
data = map(lambda x: -int(x[1:]) if "L" in x else int(x[1:]), data)
sm = 50
p = 0
for d in data:
    sm = (sm + d) % 100
    if sm == 0:
        p += 1
print(p)
