import sys
def get_prefix_xor(n):
    if n < 0:
        return 0
    remainder = n % 4
    if remainder == 0:
        return n
    elif remainder == 1:
        return 1
    elif remainder == 2:
        return n + 1
    else:
        return 0
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    A = int(input_data[0])
    B = int(input_data[1])
    ans = get_prefix_xor(B) ^ get_prefix_xor(A - 1)
    print(ans)
if __name__ == '__main__':
    solve()

