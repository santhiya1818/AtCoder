l1 = []
l2 = []
m = int(input(""))
n = int(input(""))
for i in range(m):
    num1 = int(input(""))
    l1.append(num1)
for j in range(n):
    num2 = int(input(""))
    l2.append(num2)
r = min(m,n)
l1.sort()
l2.sort()
flag = 0
i =0
j =0
while i < m and j < n:
    if (l2[j] <= 2 * l1[i]):
        i+=1
        j+=1
        flag+=1
    else:
        i+=1
print(flag)