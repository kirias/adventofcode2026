
import time
import re
start_time = time.time()

nodes = {}
nodes_delta = {}
nodes_between = {}
nodes_between_2 = {}

nodes_equals = {}

def add_chain(prev_nodes, node):
    s = prev_nodes.copy()
    s.add(node)
    return s

def get_node(node, prev_nodes=None):
    # print(node)
    if not prev_nodes:
        prev_nodes = set()
    if node in prev_nodes:
        return None
    
    prev_nodes = prev_nodes.copy()
    prev_nodes.add(node)
    if node in nodes:
        return nodes[node]
    if node in nodes_equals:
        for record in nodes_equals[node]:
            result = get_node(record, prev_nodes)
            if result:
                nodes[node] = result
                return result

    if node in nodes_delta:
        for record in nodes_delta[node]:
            dx, dy, frm = record
            result = get_node(frm, prev_nodes)
            if result:
                frm_node_x, frm_node_y = result
                nodes[node] = (frm_node_x + dx, frm_node_y + dy)
                return nodes[node]
    if node in nodes_between:
        for record in nodes_between[node]:
            frm1, frm2 = record

            result1 = get_node(frm1, prev_nodes)
            result2 = get_node(frm2, prev_nodes)
            if result1 and result2:
                frm_node1_x, frm_node1_y = result1
                frm_node2_x, frm_node2_y = result2

                nodes[node] = (frm_node1_x + (frm_node2_x - frm_node1_x) // 2, frm_node1_y + (frm_node2_y - frm_node1_y) // 2)
                return nodes[node]
    if node in nodes_between_2:
        for record in nodes_between_2[node]:
            frm1, frm2 = record

            result1 = get_node(frm1, prev_nodes)
            result2 = get_node(frm2, prev_nodes)
            if result1 and result2:
                frm_node1_x, frm_node1_y = result1
                frm_node2_x, frm_node2_y = result2
                nodes[node] = (2 * frm_node1_x - frm_node2_x, 2 * frm_node1_y - frm_node2_y)
                return nodes[node]

    # print('Unknown node', node)

with open('inputs/07.txt', 'r') as file:
    for line in file:
        match = re.match(r'(.+) is at (\d+),(\d+)', line)
        if match:
            nodes[match.group(1)] = (int(match.group(2)), int(match.group(3)))
            continue
        match = re.match(r'(.+) is ([+-]\d+),([+-]\d+) from (.+)', line)
        if match:
            node = match.group(1)
            if node not in nodes_delta:
                nodes_delta[node] = []
            nodes_delta[node].append( (int(match.group(2)), int(match.group(3)), match.group(4)) )

            node = match.group(4)
            if node not in nodes_delta:
                nodes_delta[node] = []
            nodes_delta[node].append( (-int(match.group(2)), -int(match.group(3)), match.group(1)) )
            continue
        match = re.match(r'(.+) is between (.+) and (.+)', line)
        if match:
            node = match.group(1)
            if node not in nodes_between:
                nodes_between[node] = []
            nodes_between[node].append( (match.group(2), match.group(3)) )


            node = match.group(2)
            if node not in nodes_between_2:
                nodes_between_2[node] = []
            nodes_between_2[node].append( (match.group(1), match.group(3)) )
            continue
        # print('Unknown pattern')

    for key1 in nodes_between:
        for key2 in nodes_between:
            if nodes_between[key1] == nodes_between[key2] and key1 != key2:
                if key1 not in nodes_equals:
                   nodes_equals[key1] = []
                if key2 not in nodes_equals:
                   nodes_equals[key2] = []
                nodes_equals[key1].append(key2)
                nodes_equals[key2].append(key1)

    for key1 in nodes_delta:
        for key2 in nodes_delta:
            if nodes_delta[key1] == nodes_delta[key2] and key1 != key2:
                if key1 not in nodes_equals:
                   nodes_equals[key1] = []
                if key2 not in nodes_equals:
                   nodes_equals[key2] = []
                nodes_equals[key1].append(key2)
                nodes_equals[key2].append(key1)

    print(len(nodes_equals))
    print(f"Part 1: {get_node('SHOVEL')}")

    print(f"Part 2: {get_node('X')}")


print(f"Time: {time.time() - start_time}")