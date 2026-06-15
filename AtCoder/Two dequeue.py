import sys
input = sys.stdin.readline
T = int(input())
for _ in range(T):
    N = int(input())
    A = list(map(int, input().split()))
    ans = 1
    for center in range(N):
        l = r = center
        mn = mx = A[center]
        while True:
            expanded = False
            if l > 0:
                x = A[l - 1]
                if x < mn or x > mx:
                    l -= 1
                    mn = min(mn, x)
                    mx = max(mx, x)
                    expanded = True
            if r + 1 < N:
                x = A[r + 1]
                if x < mn or x > mx:
                    r += 1
                    mn = min(mn, x)
                    mx = max(mx, x)
                    expanded = True
            if not expanded:
                break
        ans = max(ans, r - l + 1)
    print(ans)