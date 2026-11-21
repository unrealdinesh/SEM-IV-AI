from collections import deque


def water_jug(capacity1, capacity2, target):

    start = (0, 0)

    queue = deque([start])
    visited = {start}

    # Store previous state and operation
    parent = {
        start: (None, "Start")
    }

    while queue:

        current = queue.popleft()

        x, y = current

        # Goal
        if x == target or y == target:
            print_solution(parent, current)
            return

        states = [
            ((capacity1, y), "Fill Jug 1"),
            ((x, capacity2), "Fill Jug 2"),
            ((0, y), "Empty Jug 1"),
            ((x, 0), "Empty Jug 2"),

            # Pour Jug 1 -> Jug 2
            (
                (
                    x - min(x, capacity2 - y),
                    y + min(x, capacity2 - y)
                ),
                "Pour Jug 1 -> Jug 2"
            ),

            # Pour Jug 2 -> Jug 1
            (
                (
                    x + min(y, capacity1 - x),
                    y - min(y, capacity1 - x)
                ),
                "Pour Jug 2 -> Jug 1"
            )
        ]

        for next_state, operation in states:

            if next_state not in visited:

                visited.add(next_state)

                parent[next_state] = (
                    current,
                    operation
                )

                queue.append(next_state)

    print("No solution exists.")


def print_solution(parent, goal):

    path = []

    current = goal

    while current is not None:

        previous, operation = parent[current]

        path.append((operation, current))

        current = previous

    path.reverse()

    print("\nSolution:\n")

    for operation, state in path:
        print(f"{operation:<22} → {state}")

    print("\nGoal reached!")


# ---- Take capacities and target as input ----
capacity1 = int(input("Enter capacity of Jug 1: "))
capacity2 = int(input("Enter capacity of Jug 2: "))
target = int(input("Enter target amount: "))

water_jug(capacity1, capacity2, target)
