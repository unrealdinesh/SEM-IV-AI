import heapq

def astar(edges, start, goal, heuristic):
    graph = {}

    # build adjacency list
    for a, b, cost in edges:
        graph.setdefault(a, []).append((b, cost))
        graph.setdefault(b, []).append((a, cost))

    visited = set()
    frontier =[(heuristic[start], start)]

    g_cost = {
        start: 0,
    }

    while frontier:
        f, node = heapq.heappop(frontier)

        if node in visited:
            continue

        visited.add(node)

        print(
            "Visiting:",
            node,
            "g =", g_cost[node],
            "h =", heuristic[node],
            "f =", f
        )

        if node == goal:
            print("Goal found:", node)
            return True
        
        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                new_g = g_cost[node] + cost

                if new_g < g_cost.get(neighbor, float("inf")):
                    g_cost[neighbor] = new_g
                    f = new_g + heuristic[neighbor]
                    heapq.heappush(frontier, (f, neighbor))
        
    print("Goal not found")
    return False




edges = [
    ["A", "B", 2],
    ["A", "C", 5],
    ["B", "D", 4],
    ["C", "E", 1],
    ["D", "F", 3],
    ["E", "F", 2]
]

heuristic = {
    "A": 6,
    "B": 5,
    "C": 3,
    "D": 3,
    "E": 1,
    "F": 0
}

astar(edges, "A", "F", heuristic)