from collections import Counter, deque
from math import prod

import time
start_time = time.time()

pattern = 'roygbv'
SEQ_LEN = len(pattern)

with open('inputs/02.txt', 'r') as file:
    line = file.readline().rstrip()

    total_len = 0
    position = 0
    for c in line:
        next_pos = pattern.index(c)
        if next_pos == position:
            total_len += SEQ_LEN
        else:
            total_len += (next_pos - position) % SEQ_LEN
            position = next_pos

    print(f'Part 1: {total_len}') # 3559

    
    colors = Counter(line)

    max_len = 6 * colors['r']
    pos = 0
    for c in pattern[:0:-1]: # all other colors in reverse except the first one
        if c in colors:
            max_len += (pattern.index(c) - pos) % 6
            max_len += (colors[c] - 1) * 6
            pos = pattern.index(c)
    print(f'Part 2: {max_len}')


    paths = deque()
    for c in colors:
        cc = colors[c]
        left = colors.copy()
        del left[c]
        paths.append((0, 0, c, cc, left)) # pos, len, next color, next color count, left colors

    while paths[0][2]:
        position, cur_len, color, color_count, next_colors = paths.popleft()
        
        next_pos = pattern.index(color)
        if next_pos == position:
            cur_len += SEQ_LEN
        else:
            cur_len += (next_pos - position) % SEQ_LEN
        cur_len += SEQ_LEN * (color_count - 1)

        if next_colors:
            for c in next_colors:
                cc = next_colors[c]
                left = next_colors.copy()
                del left[c]
                paths.append((next_pos, cur_len, c, cc, left))
        else:
            paths.append((None, cur_len, None, None, None))

    max_len = max(paths, key=lambda q: q[1])[1]

    print(f'Part 2: {max_len}') # 5833

    print(f"Time: {time.time() - start_time}")