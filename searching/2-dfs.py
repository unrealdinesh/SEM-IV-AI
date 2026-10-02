def dfs(edges, start):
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
    stack = [start]

    while stack:
        node = stack.pop();

        if node in visited:
            continue
        visited.add(node)
        print(node);
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(neighbor)



edges = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]]
dfs(edges, 0);