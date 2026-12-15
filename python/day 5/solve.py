from collections import deque

def map_btn(code):
    s = code[1:-1]
    if s == "oct":
        return lambda x: int(f"{x:o}")
    if s == "bksp":
        return lambda x: x // 10
    if "->" in s:
        a, b = s.split("->")
        return lambda x: int(str(x).replace(a, b))
    if s[0] == "*":
        n = int(s[1:])
        return lambda x: x * n
    if s[0] == "/":
        n = int(s[1:])
        return lambda x: x // n
    if s.isdigit():
        return lambda x: int(f"{x}{s}")
    raise ValueError(f"fk")


btns = [map_btn(b) for b in open("in").read().split()]

seen = {0: 0}
queue = deque([0])
while queue:
    cur = queue.popleft()
    if seen[cur] == 3:
        continue
    for btn in btns:
        res = btn(cur)
        if res not in seen:
            seen[res] = seen[cur] + 1
            queue.append(res)
print("part 1 : ", sum(seen))

seen = set()
queue = deque([0])

while len(queue) != 0:
    cur = queue.pop()
    seen.add(cur)
    for btn in btns:
        res = btn(cur)
        if res < 10000 and res not in seen:
            queue.append(res)
print("part 1 : ", sum(seen))
