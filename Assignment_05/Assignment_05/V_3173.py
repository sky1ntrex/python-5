
a = list(map(int, input().split()))
counts = {}
record = 0
for x in a:
    counts[x] = counts.get(x, 0) + 1
    if counts[x] > record:
        record = counts[x]
        best = x
print(best)

