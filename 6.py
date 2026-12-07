from collections import defaultdict, deque
from math import isqrt

def bfs(start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist

graph = defaultdict(set)
for line in open("./input/6").read().splitlines():
    node, neighbors = line.split('-')
    for neighbor in neighbors.split(','):
        graph[node].add(neighbor)
        graph[neighbor].add(node)
sidelen = isqrt(len(graph)) - 1
corners = [node for node in graph if len(graph[node]) == 2]
for node in graph:
    d = bfs(node)
    if all(d[corners[i]] == sidelen for i in range(4)):
        print("Part 1:", node)
        break