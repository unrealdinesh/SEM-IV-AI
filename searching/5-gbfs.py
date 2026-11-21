import heapq

def gbfs(graph, start, goal, heuristic):
    counter = 0
    # Priority queue stores: (heuristic_value, counter, path)
    frontier = [(heuristic.get(start, 0), counter, [start])]
    visited = set()

    while frontier:
        h, _, path = heapq.heappop(frontier)
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    counter += 1
                    heapq.heappush(frontier, (heuristic.get(neighbor, 0), counter, path + [neighbor]))

    return None


# ---- Take the graph as input ----
graph = {}
n = int(input("Enter number of nodes: "))

for i in range(1, n + 1):
    node = input("Enter node " + str(i) + ": ")
    neighbors = input("Enter neighbors of " + node + " (separated by spaces): ").split()
    graph[node] = neighbors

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
    path = gbfs(graph, start, goal, heuristic)

    if path:
        print("\nStart node:", start)
        print("Goal node:", goal)
        print("Path:", " -> ".join(path))
        print("Steps:", len(path) - 1)
    else:
        print(f"\nNo path found from {start} to {goal}")
