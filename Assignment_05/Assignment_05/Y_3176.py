
queens = []
attack = False
for i in range(8):
    x, y = map(int, input().split())
    for x2, y2 in queens:
        if x == x2 or y == y2 or abs(x - x2) == abs(y - y2):
            attack = True
    queens.append((x, y))
if attack:
    print("YES")
else:
    print("NO")

