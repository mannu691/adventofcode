grid = open("in").read().split()
points = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}

total = 0
for r1, c1 in points:
    for r2, c2 in points:
        dr, dc = r2 - r1, c2 - c1
        if dr < 0 or dc <= 0:
            continue
        if (r1 + dc, c1 - dr) in points and (r2 + dc, c2 - dr) in points:
            total += 1

print(total)
