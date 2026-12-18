
a = list(map(int, input().split()))
best = None
for x in a:
    if x > 0 and (best is None or x < best):
        best = x
print(best)

