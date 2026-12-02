from collections import Counter

wheel = "roygbv"
N = len(wheel)
counts = Counter(open("in").read().strip())
total = 0
cur = 0
for color in "rvbgyo":
    if n := counts[color]:
        i = wheel.index(color)
        total += (n - 1) * N + (i - cur - 1) % N + 1
        cur = i

print(total)
