
def reverse_part(a, left, right):
    while left < right:
        a[left], a[right] = a[right], a[left]
        left += 1
        right -= 1

a = list(map(int, input().split()))
n = len(a)

k = int(input()) % n
if k != 0:
    reverse_part(a, 0, n - 1)
    reverse_part(a, 0, k - 1)
    reverse_part(a, k, n - 1)
print(*a)
