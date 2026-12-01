from collections import Counter
import heapq

counts = Counter(int(x) for x in open("in").read().split())
top3 = heapq.nlargest(3,counts.items(),key=lambda i:i[1])
bottom3 = heapq.nsmallest(3,counts.items(),key=lambda i:i[1])

total = 1
for it in top3:
    total *= it[0]

total2 = 1
for it in bottom3:
    total2 *= it[0]

print(total)
print(total2)