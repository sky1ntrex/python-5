
a = list(map(int, input().split()))
height = int(input())
position = 1
for x in a:
    if x < height:
        break
    position += 1
print(position)

