from collections import deque
from http import server
from itertools import product

inp = open("in").read().strip().split()
mp = {}
for line in inp:
    cur, cons = line.split("-", 1)
    cons = cons.split(",")
    mp.setdefault(cur, set()).update(cons)
    for con in cons:
        mp.setdefault(con, set()).add(cur)


def search(start, target):
    parent = {start: None}
    queue = deque([start])
    while len(queue) != 0:
        cur = queue.popleft()
        if cur == target:
            break
        for ne in mp[cur]:
            if ne not in parent:
                parent[ne] = cur
                queue.append(ne)
    if target not in parent:
        return []
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    return path[::-1]


def reachable(start, max_dist):
    dist = {start: 0}
    queue = deque([start])
    while len(queue) != 0:
        cur = queue.popleft()
        for ne in mp[cur]:
            if ne not in dist or dist[ne] < dist[cur] + 1:
                dist[ne] = dist[cur] + 1
                if dist[ne] < max_dist:
                    queue.append(ne)
    return set([k for k, v in dist.items() if v == max_dist])


corners = [k for k, v in mp.items() if len(v) == 2]
cors = [None, None, None, None]

cors[0] = corners[0]
cors[1] = corners[1]
cors[2] = corners[2]
cors[3] = corners[3]
a = search(corners[0], corners[1])
b = search(corners[0], corners[2])
if len(a) < len(b):
    cors[2] = corners[3]
    cors[3] = corners[2]
    b = search(corners[0], corners[3])
    c = search(corners[1], corners[2])
elif len(a) > len(b):
    cors[1] = corners[3]
    cors[3] = corners[1]
    a = search(corners[0], corners[3])
    c = search(corners[1], corners[2])
else:
    c = search(corners[1], corners[3])
st1 = a[len(a) // 2]
st2 = b[len(b) // 2]
st3 = c[len(c) // 2]
mid = (
    reachable(st1, len(a) // 2)
    & reachable(st2, len(b) // 2)
    & reachable(st3, len(c) // 2)
)
mid = [m for m in mid if len(mp[m]) == 4][0]

x1, y1 = 47, 30
x2, y2 = 29, 59
x3, y3 = 56, 35


def local_coords(id):
    d1 = len(search(cors[0], id)) - 1
    d2 = len(search(cors[1], id)) - 1
    r = (d1 - d2 + (len(a) - 1)) // 2
    c = (d1 + d2 - (len(a) - 1)) // 2
    return r, c


r1, c1 = local_coords("1")
r2, c2 = local_coords("2")
r3, c3 = local_coords("3")

dr, dc = r2 - r1, c2 - c1
dx, dy = x2 - x1, y2 - y1

swp = False
xn, yn = 1, 1
xs, ys = 0, 0
if abs(dr) == abs(dy) and abs(dc) == abs(dx):
    dr, dc = dc, dr
    swp = True
xn, yn = dr // dx, dc // dy

nr, nc = r1, c1
if swp:
    nr, nc = nc, nr
nr, nc = xn * nr, yn * nc
xs, ys = x1 - nr, y1 - nc

nr, nc = r3, c3
if swp:
    nr, nc = nc, nr
nr, nc = xn * nr, yn * nc
nr, nc = nr + xs, nc + ys
assert nr == x3 and nc == y3

r26, c26 = local_coords("2026")
nr, nc = r26, c26
if swp:
    nr, nc = nc, nr
nr, nc = xn * nr, yn * nc
nr, nc = nr + xs, nc + ys
print(nr, nc)
