data = open("in").read().split(",")
data = map(lambda x: x.strip().split("-"), data)

for start, end in data:
    sl = len(start)
    el = len(end)
    # for a 
    print(el//2)
