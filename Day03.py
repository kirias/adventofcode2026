from collections import Counter, deque


import time
start_time = time.time()



with open('inputs/03.txt', 'r') as file:
    
    matrix = [list(line.strip()) for line in file]
    width = len(matrix[0])

    total_sq = 0

    for i in range(width - 1):
        for j in range(width - 1):
            if matrix[i][j] != '#':
                continue
            max_width = width - max(i, j)
            for k in range(1, max_width):
                if matrix[i][j + k] == '#' and \
                    matrix[i + k][j] == '#' and \
                    matrix[i + k][j + k] == '#':
                    total_sq += 1


    print(f'Part 1: {total_sq}') # 359


    total_sq_rotated = 0

    def count_sq(x1, y1, x2, y2):

        # print('Working on square')
        # for i in range(x1, x2 + 1):
        #     for j in range(y1, y2 + 1):
        #         print(matrix[i][j], end='')
        #     print()
        
        # hor line
        mask_hl1, mask_hl2 = 0, 0
        for i in range(x1 + 1, x2): # ignoring first and last, rotated only
            if matrix[i][y1] == '#':
                mask_hl1 = mask_hl1 | 1<<(x2 - i)
            if matrix[x1 + x2 - i][y2] == '#':
                mask_hl2 = mask_hl2 | 1<<(x2 - i)
        if mask_hl1 & mask_hl2 == 0:
            return 0 # early exit
        mask_vl1, mask_vl2 = 0, 0
        for i in range(y1 + 1, y2):
            if matrix[x1][i] == '#':
                mask_vl1 = mask_vl1 | 1<<(i - y1)
            if matrix[x2][y1 + y2 - i] == '#':
                mask_vl2 = mask_vl2 | 1<<(i - y1)
        mask = mask_hl1 & mask_hl2 & mask_vl1 & mask_vl2

        # print(f'Found: {mask.bit_count()}')
        return mask.bit_count()

    for i in range(width - 1):
        for j in range(width - 1):
            max_width = width - max(i, j)
            for k in range(1, max_width):
                total_sq_rotated += count_sq(i, j, i + k, j + k)

    print(f'Part 2: {total_sq + total_sq_rotated}') # 1945

    print(f"Time: {time.time() - start_time}")