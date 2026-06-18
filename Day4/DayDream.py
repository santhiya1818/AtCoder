import sys
def solve():
    S = sys.stdin.read().split()[0]
    words = ["dream", "dreamer", "erase", "eraser"]
    i = len(S)
    while i > 0:
        match_found = False
        for word in words:
            if S.endswith(word, 0, i):
                i -= len(word)
                match_found = True
                break 
        if not match_found:
            print("NO")
            return
    print("YES")
if __name__ == '__main__':
    solve()

