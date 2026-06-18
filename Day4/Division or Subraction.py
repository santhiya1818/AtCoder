import sys
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    N = int(input_data[0])
    valid_K = set()
    M = N - 1
    i = 2
    while i * i <= M:
        if M % i == 0:
            valid_K.add(i)
            valid_K.add(M // i)
        i += 1
    if M >= 2:
        valid_K.add(M)
    divisors_of_N = set()
    i = 2
    while i * i <= N:
        if N % i == 0:
            divisors_of_N.add(i)
            divisors_of_N.add(N // i)
        i += 1
    divisors_of_N.add(N)
    for K in divisors_of_N:
        if K < 2:
            continue
        temp = N
        while temp % K == 0:
            temp //= K
        if temp % K == 1:
            valid_K.add(K)
    print(len(valid_K))
if __name__ == '__main__':
    solve()

