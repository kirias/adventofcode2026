from collections import Counter
from math import prod

with open('inputs/01.txt', 'r') as file:
    ids = Counter(line.strip() for line in file)

    most_common = ids.most_common()

    mult_most_common = prod(int(k) for k, v in most_common[:3])
    mult_least_common = prod(int(k) for k, v in most_common[-3:])

    print(f'Part 1: {mult_most_common}')
    print(f'Part 2: {mult_least_common}')
