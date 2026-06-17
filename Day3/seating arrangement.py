import sys
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    t = int(input_data[0])
    idx = 1    
    results = []
    for _ in range(t):
        n = int(input_data[idx])
        x = int(input_data[idx+1])
        s = int(input_data[idx+2])
        u = input_data[idx+3]
        idx += 4        
        unoccupied_tables = x  
        remaining_seats = 0    
        floating_ambiverts = 0 
        people_kicked_out = 0         
        for char in u:
            if char == 'I':
                if unoccupied_tables > 0:
                    unoccupied_tables -= 1
                    remaining_seats += (s - 1)
                else:
                    people_kicked_out += 1                    
            elif char == 'A':
                if remaining_seats > 0:
                    remaining_seats -= 1
                    floating_ambiverts += 1
                elif unoccupied_tables > 0:
                    unoccupied_tables -= 1
                    remaining_seats += (s - 1)
                else:
                    people_kicked_out += 1
            elif char == 'E':
                if remaining_seats > 0:
                    remaining_seats -= 1
                elif floating_ambiverts > 0 and unoccupied_tables > 0:
                    floating_ambiverts -= 1
                    unoccupied_tables -= 1
                    remaining_seats += (s - 1)
                else:
                    people_kicked_out += 1
        results.append(str(n - people_kicked_out))
    print('\n'.join(results))
if __name__ == '__main__':
    solve()
