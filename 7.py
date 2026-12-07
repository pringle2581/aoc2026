nodes, between, relative = {}, {}, {}
for line in open("./input/7").read().splitlines():
    if "at" in line:
        node, _, _, rawcoords = line.split()
        nodes[node] = tuple(int(i) for i in rawcoords.split(','))
    elif "between" in line:
        node, _, _, btw1, _, btw2 = line.split()
        between[node] = (btw1, btw2)
    elif "from" in line:
        node, _, rawcoords, _, relnode = line.split()
        relative[node] = (relnode, tuple(int(i) for i in rawcoords.split(',')))
while 'SHOVEL' not in nodes:
    for node, (btw1, btw2) in between.items():
        if node not in nodes:
            if btw1 in nodes and btw2 in nodes:
                x1, y1 = nodes[btw1]
                x2, y2 = nodes[btw2]
                nodes[node] = ((x1 + x2) // 2, (y1 + y2) // 2)
    for node, (relnode, relcoords) in relative.items():
        if node not in nodes:
            if relnode in nodes:
                nodes[node] = tuple(map(sum, zip(nodes[relnode], relcoords)))
x,y = nodes['SHOVEL']
print("Part 1:", f"{x},{y}")