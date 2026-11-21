def dls(graph, current, goal, limit, path=None):
    if path is None:
        path = [current]

    if current == goal:
        return path

    if limit <= 0:
        return None

    for neighbor in graph.get(current, []):
        if neighbor not in path:   # avoid cycles within the current path
            result = dls(graph, neighbor, goal, limit - 1, path + [neighbor])
            if result is not None:
                return result

    return None


# ---- Take the graph as input ----
graph = {}
n = int(input("Enter number of nodes: "))

for i in range(1, n + 1):
    node = input("Enter node " + str(i) + ": ")
    neighbors = input("Enter neighbors of " + node + " (separated by spaces): ").split()
    graph[node] = neighbors

# ---- Take start, goal, and limit as input ----
start = input("Enter start node: ")
goal = input("Enter goal node: ")
limit = int(input("Enter depth limit: "))

# ---- Check that the nodes exist ----
if start not in graph or goal not in graph:
    print("Start or goal node is not in the graph")
else:
    path = dls(graph, start, goal, limit)

    if path:
        print("Start node:", start)
        print("Goal node:", goal)
        print("Depth limit:", limit)
        print("Path:", " -> ".join(path))
        print("Steps:", len(path) - 1)
    else:
        print(f"No path found from {start} to {goal} within depth limit {limit}")
