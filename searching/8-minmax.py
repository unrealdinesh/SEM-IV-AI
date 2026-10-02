def minimax(tree, maximizing):

    # Terminal node
    if isinstance(tree, int):
        return tree

    if maximizing:

        best = float("-inf")

        for child in tree:
            value = minimax(child, False)
            best = max(best, value)

        return best

    else:

        best = float("inf")

        for child in tree:
            value = minimax(child, True)
            best = min(best, value)

        return best


tree = [
    [3, 5],
    [2, 9]
]

result = minimax(tree, True)

print("Minimax value:", result)