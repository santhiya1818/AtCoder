import sys
def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return   
    t = int(data[0])
    idx = 1    
    out = []
    for _ in range(t):
        n = int(data[idx])
        a = [int(x) for x in data[idx+1 : idx+1+n]]
        idx += 1 + n
        block_count = {}
        prev = None
        for x in a:
            if x != prev:
                block_count[x] = block_count.get(x, 0) + 1
                prev = x
        problematic = {val for val, count in block_count.items() if count > 1}
        if not problematic:
            out.append("YES")
            continue
        if any(block_count[val] > 3 for val in problematic):
            out.append("NO")
            continue
        candidates = set()
        for i in range(n):
            if a[i] in problematic:
                if i == 0 or i == n - 1 or a[i] != a[i-1] or a[i] != a[i+1]:
                    candidates.add(i)
                    if i > 0: candidates.add(i - 1)
                    if i < n - 1: candidates.add(i + 1)                    
        candidates = list(candidates)
        found = False
        for i in range(len(candidates)):
            for j in range(i + 1, len(candidates)):
                u, v = candidates[i], candidates[j]
                a[u], a[v] = a[v], a[u]
                is_valid = True
                seen = set()
                last = None
                for x in a:
                    if x != last:
                        if x in seen:
                            is_valid = False
                            break
                        seen.add(x)
                        last = x
                a[u], a[v] = a[v], a[u]               
                if is_valid:
                    found = True
                    break
            if found:
                break                
        if found:
            out.append("YES")
        else:
            out.append("NO")            
    print('\n'.join(out))
if __name__ == '__main__':
    solve()

