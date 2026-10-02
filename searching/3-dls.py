def dls(edges, start, limit):
    graph = {}

    for edge in edges:
        a, b = edge
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
        graph[b].append(a)

    visited = set();
    stack = [(start, 0)]

    while stack:
        node, depth = stack.pop();

        if node in visited:
            continue
        visited.add(node)
        print(node, "depth:", depth)
        if depth < limit:
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append((neighbor, depth + 1))



edges = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [3, 6], [4, 7], [5, 8], [6, 9], [7, 10]]
dls(edges, 0, 2);