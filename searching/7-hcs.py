def hill_climbing(graph, start, goal, values):
    current_node = start
    path = [current_node]

    while True:
        if current_node == goal:
            return path, "Goal reached"

        neighbors = graph.get(current_node, [])
        if not neighbors:
            return path, "Dead end (no neighbors)"

        # Find best neighbor with higher objective/value
        best = current_node
        for neighbor in neighbors:
            if neighbor not in path and values.get(neighbor, float("-inf")) > values.get(best, float("-inf")):
                best = neighbor

        # If no neighbor is strictly better, we hit a local maximum
        if best == current_node:
            return path, f"Local maximum reached at node {current_node} with value {values.get(current_node)}"

        current_node = best
        path.append(current_node)


# ---- Take the graph as input ----
graph = {}
n = int(input("Enter number of nodes: "))

for i in range(1, n + 1):
    node = input("Enter node " + str(i) + ": ")
    neighbors = input("Enter neighbors of " + node + " (separated by spaces): ").split()
    graph[node] = neighbors

# ---- Take evaluation values for each node ----
values = {}
print("\nEnter value for each node (higher is better):")
for node in graph:
    values[node] = float(input(f"Enter value for {node}: "))

# ---- Take start and goal as input ----
start = input("\nEnter start node: ")
goal = input("Enter goal node: ")

# ---- Check that the nodes exist ----
if start not in graph or goal not in graph:
    print("Start or goal node is not in the graph")
else:
    path, status = hill_climbing(graph, start, goal, values)

    print("\nStart node:", start)
    print("Goal node:", goal)
    print("Path taken:", " -> ".join(path))
    print("Steps:", len(path) - 1)
    print("Status:", status)
