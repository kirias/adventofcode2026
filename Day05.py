
import time
start_time = time.time()

def apply_op(num, op):
    match op:
        case '[9]':
            result = num * 10 + 9
        case '[3]':
            result = num * 10 + 3
        case '[bksp]':
            result = num // 10
        case '[*9]':
            result = num * 9
        case '[*5]':
            result = num * 5
        case '[/2]':
            result = num // 2
        case '[oct]':
            result = int(oct(num)[2:])
        case '[1->9]':
            result = int(str(num).replace('1', '9'))
        case '[0->2]':
            result = int(str(num).replace('0', '2'))
        case _:
            raise Exception(f'Not implemented {op}')
    if result > 9999:
        return num
    else:
        return result
    

with open('inputs/05.txt', 'r') as file:
    btns = file.readline().rstrip().split(' ');

    results = set()
    results.add(0)
    for i in range(len(btns)):
        frst_num = apply_op(0, btns[i])
        results.add(frst_num)
        for j in range(len(btns)):
            sec_num = apply_op(frst_num, btns[j])
            results.add(sec_num)
            for k in range(len(btns)):
                thrd_num = apply_op(sec_num, btns[k])
                results.add(thrd_num)
    print(f'Part 1: {sum(results)}')

    results = set()
    results.add(0)
    ops_set = { (0, btn) for btn in btns}
    while ops_set:
        num, btn = ops_set.pop()
        op_res = apply_op(num, btn)
        if op_res not in results:
            results.add(op_res)
            ops_set.update({ (op_res, btn) for btn in btns} )

    print(f'Part 1: {sum(results)}')


print(f"Time: {time.time() - start_time}")