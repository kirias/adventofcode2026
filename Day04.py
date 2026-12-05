
import time
start_time = time.time()

def pattern_match(line, pattern):
    pattern_list = list(pattern)
    pattern_len = len(pattern_list)
    for i in range(len(line)):
        if line[i] == '?':
            continue
        if pattern_list[i % pattern_len] == '?':
            pattern_list[i % pattern_len] = line[i]
            continue
        if line[i] != pattern_list[i % pattern_len]:
            return False
    return True
        
        


def count_min(line: str):
    for i in range(len(line)):
        if pattern_match(line, line[:i+1]):
            return i + 1
    return 0

with open('inputs/04.txt', 'r') as file:
    min_instructions = 0
    full_line_list = []
    for line in file:
        min_instructions += count_min(line.rstrip())
        full_line_list.append(line.rstrip())
    print(f'Part 1: {min_instructions}')

    full_line = "".join(full_line_list)

    print(f'Part 2: {count_min(full_line)}')


print(f"Time: {time.time() - start_time}")