
a = list(map(int, input().split()))
write = 0
for i in range(len(a)):
    if a[i] != 0:
        a[write], a[i] = a[i], a[write]
        write += 1
print(*a)

