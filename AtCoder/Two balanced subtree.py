N = int(input())
M = 2 * N - 1
ans = [0] * (M + 1)
cur = 1
def dfs(v):
    global cur
    if v > M:
        return
    dfs(v * 2)
    ans[v] = cur
    cur += 1
    dfs(v * 2 + 1)
dfs(1)
print(*ans[1:])