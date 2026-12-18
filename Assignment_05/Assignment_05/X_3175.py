
n, k = map(int, input().split())
pins = ["I"] * n
for throw in range(k):
    left, right = map(int, input().split())
    for i in range(left - 1, right):
        pins[i] = "."
print("".join(pins))

