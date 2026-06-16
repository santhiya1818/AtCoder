x = int(input(""))
k = int(input(""))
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
        for j in range(2,k+1):
            if(i-j >= 0):
                cur = dp[i-j] + abs(l[i] - l[i-j])
                m1 = min(m1,cur)
        dp.append(m1)
print(dp[x-1])