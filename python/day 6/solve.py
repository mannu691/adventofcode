from collections import deque

graph = {}
for line in open("in").read().split():
    node, rest = line.split("-", 1)
    for nb in rest.split(","):
        graph.setdefault(node, set()).add(nb)
        graph.setdefault(nb, set()).add(node)


def bfs(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        for nb in graph[cur]:
            if nb not in dist:
                dist[nb] = dist[cur] + 1
                q.append(nb)
    return dist


ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

corners = [n for n, nb in graph.items() if len(nb) == 2]
dists = [bfs(c) for c in corners]
center = next(n for n in graph if len({d[n] for d in dists}) == 1)
print("part 1 :", center)

c0 = corners[0]
d0 = bfs(c0)
c1 = min(corners[1:], key=d0.__getitem__)
d1 = bfs(c1)
W = d0[c1]


def local(n):
    return (d0[n] - d1[n] + W) // 2, (d0[n] + d1[n] - W) // 2


TRANSFORMS = [
    lambda u, v: (u, v),
    lambda u, v: (-v, u),
    lambda u, v: (-u, -v),
    lambda u, v: (v, -u),
    lambda u, v: (-u, v),
    lambda u, v: (v, u),
    lambda u, v: (u, -v),
    lambda u, v: (-v, -u),
]

for t in TRANSFORMS:
    tx, ty = t(*local("1"))
    ox, oy = ANCHORS["1"][0] - tx, ANCHORS["1"][1] - ty

    def place(n):
        x, y = t(*local(n))
        return x + ox, y + oy

    if all(place(k) == v for k, v in ANCHORS.items()):
        print("part 2 :", *place("2026"))
        break
