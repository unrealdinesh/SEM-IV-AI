from collections import deque

def bfs(edges, startIndex):
    queue = deque([startIndex])
    visited = set()
    graph = {}

    for edge in edges:
        a, b = edge
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
        graph[b].append(a)
    while queue:
        node = queue.popleft();

        if node in visited:
            continue
        visited.add(node)
        print(node);

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)

edges = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]]
bfs(edges, 0);