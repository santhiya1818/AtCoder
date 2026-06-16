x = int(input(""))
l = []
for i in range(x):
    num = int(input(""))
    l.append(num)
dp = []
dp.append(0)
for i in range(1,x):
    if(i-1 == 0):
        n1 = abs(l[i] - l[i-1])
        dp.append(n1)
    else:
        m1 = dp[i-1] + abs(l[i] - l[i-1])
        m2 = dp[i-2] + abs(l[i] - l[i-2])
        n2 = min(m1,m2)
        dp.append(n2)
print(dp[x-1])