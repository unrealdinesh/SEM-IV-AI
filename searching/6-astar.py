import heapq

def astar(graph, start, goal, heuristic):
    counter = 0
    # Priority queue stores: (f_score, counter, g_score, path)
    frontier = [(heuristic.get(start, 0), counter, 0, [start])]
    g_cost = {start: 0}
    visited = set()

    while frontier:
        f, _, current_g, path = heapq.heappop(frontier)
        node = path[-1]

        if node == goal:
            return path, current_g

        if node in visited:
            continue
        visited.add(node)

        for neighbor, cost in graph.get(node, []):
            new_g = current_g + cost
            if new_g < g_cost.get(neighbor, float("inf")):
                g_cost[neighbor] = new_g
                new_f = new_g + heuristic.get(neighbor, 0)
                counter += 1
                heapq.heappush(frontier, (new_f, counter, new_g, path + [neighbor]))

    return None, float("inf")


# ---- Take the graph with costs as input ----
graph = {}
n = int(input("Enter number of nodes: "))

for i in range(1, n + 1):
    node = input(f"Enter node {i}: ")
    neighbors = input(f"Enter neighbors of {node} (separated by spaces): ").split()
    graph[node] = []
    for neighbor in neighbors:
        cost = float(input(f"  Enter cost from {node} to {neighbor}: "))
        graph[node].append((neighbor, cost))

# ---- Take heuristic values as input ----
heuristic = {}
print("\nEnter heuristic values (h) for each node:")
for node in graph:
    heuristic[node] = float(input(f"Enter heuristic for {node}: "))

# ---- Take start and goal as input ----
start = input("\nEnter start node: ")
goal = input("Enter goal node: ")

# ---- Check that the nodes exist ----
if start not in graph or goal not in graph:
    print("Start or goal node is not in the graph")
else:
    path, total_cost = astar(graph, start, goal, heuristic)

    if path:
        print("\nStart node:", start)
        print("Goal node:", goal)
        print("Path:", " -> ".join(path))
        print("Steps:", len(path) - 1)
        print("Total Cost:", total_cost)
    else:
        print(f"\nNo path found from {start} to {goal}")
