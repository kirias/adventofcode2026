
from collections import deque
import time


start_time = time.time()

def get_paths(node, all_conns, prev_nodes = [], length = 0):
    if length == 4:
        copy = prev_nodes.copy()
        copy.append(node)
        yield copy
    else:
        for c in all_conns[node]:
            if len(prev_nodes) == 0 or c != prev_nodes[-1]:
                copy = prev_nodes.copy()
                copy.append(node)
                yield from get_paths(c, all_conns, copy, length + 1)

def find_all_cycles(conns):
    cycles = dict()

    for c in conns:
        for path in get_paths(c, conns):
            if path[0] == path[-1]:
                cycles[frozenset(path)] = path[0:4]
    return cycles

def calc_all_diagonals(cycles: dict):
    for path in cycles.values():
        yield ((path[0], path[2]), (path[1], path[3]))
        yield ((path[1], path[3]), (path[0], path[2]))

def build_line(diagonal, direction, diagonals):
    ends, sides = diagonal
    for d_ends, d_sides in diagonals:
        if direction in d_ends:
            if ends != d_ends:
                if sides[0] not in d_sides and sides[1] not in d_sides:
                    if d_ends[0] == direction:
                        yield d_ends[1]
                        yield from build_line((d_ends, d_sides), d_ends[1], diagonals)
                    else:
                        yield d_ends[0]
                        yield from build_line((d_ends, d_sides), d_ends[0], diagonals)

def build_full_lines(d, diagonals, previous_diagonals):
    for prev in previous_diagonals:
        for i in range(len(prev) - 1):
            if (d[0][0] == prev[i] and d[0][1] == prev[i + 1]) or \
                (d[0][0] == prev[i + 1] and d[0][1] == prev[i]):
                return
    line = []
    line.extend(reversed(list(build_line(d, d[0][0], diagonals))))
    line.append(d[0][0])
    line.append(d[0][1])
    line.extend(build_line(d, d[0][1], diagonals))
    return line

with open('inputs/06.txt', 'r') as file:
    conns = []
    values = {}
    
    for line in file:
        c = line.rstrip().split('-')
        left = c[0]
        right = c[1].split(',')
        for r in right:
            conns.append((left, r))
            conns.append((r, left))
            if left not in values:
                values[left] = []
            if r not in values:
                values[r] = []
            values[left].append(r)
            values[r].append(left)
    

    cycles = find_all_cycles(values)
    diagonals = list(calc_all_diagonals(cycles))

    diag_lines = []
    for d in diagonals:
        diagonal = build_full_lines(d, diagonals, diag_lines)
        if diagonal:
            diag_lines.append(diagonal)

    max_diag = max(diag_lines, key=len)
    item = max_diag[len(max_diag) // 2]
    print(f'Part 1: {item}')

    def path_contains_id(path, id):
        return id in path

    def neighbour_cycles(path, cycles):
        for c in cycles:
            count = 0
            for p in path:
                if p in c:
                    count +=1
            if count >= 2:
                yield c

    def path_transform(path, transformation):
        # 0-3 path offset
        # 4-7 reverse + 0-3 path offset
        result = path.copy()
        if transformation >= 4:
            transformation -= 4
            result.reverse()

        while transformation > 0:
            result.append(result[0])
            result.pop(0)
            transformation -= 1

        return result

    def find_for_cycle(reverse):
        first_c: list = None
        for c in cycles:
            if '1' in c:
                first_c = c
                break

        if not reverse:
            while cycles[first_c][0] != '1':
                cycles[first_c].append(cycles[first_c][0])
                cycles[first_c].pop(0)
        else:
            while cycles[first_c][3] != '1':
                cycles[first_c].append(cycles[first_c][0])
                cycles[first_c].pop(0)
            cycles[first_c].reverse()

        path_map = [(0,0), (1, 0), (1, 1), (0, 1)]

        # The light with ID 1 goes at coordinates 47,30.
        # The light with ID 2 goes at coordinates 29,59.
        # The light with ID 3 goes at coordinates 56,35.


        for x_d, y_d in ((1, 1), (-1, -1), (-1, 1), (1, -1)):
            calc_points = {}
            calc_coords = set()
            first_path = cycles[first_c]
            for i, p in enumerate(first_path):
                calc_points[p] = (47 + path_map[i][0] * x_d, 30 + path_map[i][1] * y_d)
                calc_coords.add(calc_points[p])
            _cycles = cycles.copy()
            del _cycles[first_c]

            neighbours = deque(neighbour_cycles(first_c, _cycles))

            while len(neighbours) > 0:
                next = neighbours.popleft()
                if '2026' in next and ('2' not in calc_points or '3' not in calc_points):
                    neighbours.append(next)
                    continue # we are not ready yet

                for n in next:
                    if n in calc_points:
                        known_point = n
                        break
                for transform in range(8):
                    finished = False
                    transformed = path_transform(_cycles[next], transform)
                    if transformed[0] != known_point:
                        continue # we want known point to be the first one
                    for pathx_d, pathy_d in ((1, 1), (-1, -1), (-1, 1), (1, -1)):
                        found_points = {}
                        for i, p in enumerate(transformed):
                            found_points[p] = (calc_points[known_point][0] + path_map[i][0] * pathx_d, calc_points[known_point][1] + path_map[i][1] * pathy_d)
                        matches = True
                        for fp in found_points:
                            if fp in calc_points:
                                if found_points[fp][0] != calc_points[fp][0] or found_points[fp][1] != calc_points[fp][1]:
                                    matches = False
                                    break
                            else:
                                if found_points[fp] in calc_coords: # coordinate already occupied
                                    matches = False
                                    break
                        if not matches:
                            continue
                        calc_points.update(found_points)
                        calc_coords.update(found_points.values())
                        finished = True
                        break
                    if finished:
                        break

                if '2' in calc_points:
                    if calc_points['2'] != (29,59):
                        break
                if '3' in calc_points:
                    if calc_points['3'] != (56,35):
                        break
                if '2026' in calc_points:
                    return calc_points['2026']
                
                del _cycles[next]
                next_neighbours = neighbour_cycles(next, _cycles)
                for n in next_neighbours:
                    if n not in neighbours:
                        neighbours.append(n)

    result = find_for_cycle(False) or find_for_cycle(True)
    print(f'Part 2: {result}')

print(f"Time: {time.time() - start_time}")