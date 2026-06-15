from math import gcd
MOD = 998244353
def factorize(n):
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            cnt = 0
            while n % p == 0:
                n //= p
                cnt += 1
            factors.append((p, cnt))
        p += 1 if p == 2 else 2
    if n > 1:
        factors.append((n, 1))
    return factors
def generate_divisors_phi(factors, idx=0, d=1, phi=1, res=None):
    if res is None:
        res = []
    if idx == len(factors):
        res.append((d, phi))
        return res
    p, e = factors[idx]
    generate_divisors_phi(factors, idx + 1, d, phi, res)
    power = 1
    for k in range(1, e + 1):
        power *= p
        phi_part = (p - 1) * (p ** (k - 1))
        generate_divisors_phi(factors,idx + 1,d * power,phi *phi_part,res)
    return res
def count_indices(N, A, B, d):
    g = gcd(A, d)
    if B % g != 0:
        return 0
    m = d // g
    if m == 1:
        return N
    a = A // g
    b = (-B // g) % m
    inv = pow(a, -1, m)
    r = (b * inv) % m
    first = m if r == 0 else r
    if first > N:
        return 0
    return 1 + (N - first) // m
def solve_case(N, A, B, C, D):
    E = C * B - A * D
    if E == 0:
        g = gcd(A, C)
        k = B // (A // g)
        ans = g * N * (N + 1) // 2 + k * N
        return ans % MOD
    M = abs(E)
    factors = factorize(M)
    divisors_phi = generate_divisors_phi(factors)
    ans = 0
    for d, phi_d in divisors_phi:
        cnt = count_indices(N, A, B, d)
        ans = (ans + phi_d * cnt) % MOD
    return ans
T = int(input())
for _ in range(T):
    N, A, B, C, D = map(int, input().split())
    print(solve_case(N, A, B, C, D))