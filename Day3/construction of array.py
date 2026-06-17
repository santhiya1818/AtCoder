t = int(input())
for _ in range(t):
    n = int(input())
    if n == 1:
        print(1)
        continue
    arr = []
    left = 1
    right = 2 * n
    for i in range(n):
        if i % 2 == 0:
            arr.append(right)
            right -= 1
        else:
            arr.append(left)
            left += 1
    print(*arr)
