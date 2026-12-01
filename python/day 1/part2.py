data = open("in2").read().splitlines()
data = map(lambda x: -int(x[1:]) if "L" in x else int(x[1:]), data)
sm = 50
pss = 0
for d in data:

    if d >= 0:
        pss += (sm + d) // 100
    else:
        pss += abs(d) // 100
        pss += sm != 0 and (abs(d) % 100) >= sm
    sm = (sm + d) % 100
print(pss)
