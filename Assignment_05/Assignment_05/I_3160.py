
a = list(map(int, input().split()))
best = 0
for x in a:
    if x % 2 != 0 and (best == 0 or x < best):
        best = x
print(best)

