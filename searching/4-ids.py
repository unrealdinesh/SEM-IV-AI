def dls(edges, start, limit, goal):
    graph = {}

    # Build adjacent list representation of the graph
    for edge in edges:
        a, b = edge
        if a not in graph:
            graph[a] =[]
        if b not in graph:
            graph[b] =[]
        graph[a].append(b)
        graph[b].append(a)
    
    visited = set()
    stack = [(start, 0)]

    while stack:
        node, depth = stack.pop()

        if node in visited:
            continue
        
        visited.add(node)

        if node == goal:
            print("Goal found:", node, "at depth:", depth)
            return True

        if depth < limit:
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append((neighbor, depth + 1))


def ids(edges, start, goal):
    limit = 0
    while True:
        print("\nDepth limit:", limit)
        found = dls(edges, start, limit, goal)
        if found:
            return
        limit += 1;


edges = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [3, 6], [4, 7], [5, 8], [6, 9], [7, 10]]
ids(edges, 0, 10);