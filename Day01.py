
with open('inputs/01.txt', 'r') as file:
    ids = {}
    for line in file:
        line = line.rstrip()
        if line in ids:
            ids[line] = ids[line] + 1
        else:
            ids[line] = 1

    sorted_dict = { k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=True )}

    cnt = 0
    mult_most_common = 1
    for i in sorted_dict:
        mult_most_common *= int(i)
        cnt += 1
        if cnt == 3:
            break

    cnt = 0
    mult_least_common = 1
    for i in reversed(sorted_dict):
        mult_least_common *= int(i)
        cnt += 1
        if cnt == 3:
            break
    print(f'Part 1: {mult_most_common}')
    print(f'Part 2: {mult_least_common}')
