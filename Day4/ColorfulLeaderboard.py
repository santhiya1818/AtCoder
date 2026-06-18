import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    ratings = [int(x) for x in input_data[1:]]
    fixed_colors_present = [False] * 8
    free_color_count = 0
    for r in ratings:
        if r < 400:
            fixed_colors_present[0] = True
        elif r < 800:
            fixed_colors_present[1] = True
        elif r < 1200:
            fixed_colors_present[2] = True
        elif r < 1600:
            fixed_colors_present[3] = True
        elif r < 2000:
            fixed_colors_present[4] = True
        elif r < 2400:
            fixed_colors_present[5] = True
        elif r < 2800:
            fixed_colors_present[6] = True
        elif r < 3200:
            fixed_colors_present[7] = True
        else:
            free_color_count += 1
    unique_fixed_colors = sum(fixed_colors_present)
    min_colors = max(1, unique_fixed_colors) if unique_fixed_colors == 0 else unique_fixed_colors
    max_colors = unique_fixed_colors + free_color_count
    print(f"{min_colors} {max_colors}")
if __name__ == '__main__':
    solve()

