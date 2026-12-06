from itertools import combinations

grid = open("in").read().split()
rows = [{c for c, ch in enumerate(line) if ch == "#"} for line in grid]

total = 0
for i, row in enumerate(rows):
    for c1, c2 in combinations(sorted(row), 2):
        j = i + (c2 - c1)
        if j < len(rows) and c1 in rows[j] and c2 in rows[j]:
            total += 1

print(total)