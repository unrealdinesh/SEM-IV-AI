def hill_climbing(edges, start_node, values):
    graph = {} 

    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    
    current_node = start_node

    while True:
        print("Current:", current_node, "Value:", values[current_node])
        neighbors = graph[current_node]
        
        best = current_node

        for neighbor in neighbors:
            if values[neighbor] > values[best]:
                best = neighbor

        if best == current_node:
            print(f"Local maximum reached at node {current_node} with value {values[current_node]}")
            return current_node
        
        current_node = best


edges = [
    ["A", "B"],
    ["A", "C"],
    ["B", "D"],
    ["B", "E"],
    ["C", "F"]
]

values = {
    "A": 5,
    "B": 8,
    "C": 6,
    "D": 7,
    "E": 10,
    "F": 9
}

hill_climbing(edges, "A", values)