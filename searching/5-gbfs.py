import heapq


def gbfs(edges, start, goal, heuristic):
    graph ={}

    # build adjacent list
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    
    visited = set()
    frontier = [(heuristic[start], start)]

    while frontier:
        h, node = heapq.heappop(frontier)

        if node is visited:
            continue
        
        visited.add(node)

        print("visiting node:", node, "with heuristic value:", h)

        if node == goal:
            print("Goal found:", node);
            return True

        for neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(frontier, (heuristic[neighbor], neighbor))
    print("Goal not found")


edges = [
    ["A", "B"],
    ["A", "C"],
    ["B", "D"],
    ["C", "E"],
    ["D", "F"],
    ["E", "F"]
]

heuristic = {
    "A": 3,
    "B": 4,
    "C": 3,
    "D": 1,
    "E": 8,
    "F": 0
}

gbfs(edges, "A", "F", heuristic)