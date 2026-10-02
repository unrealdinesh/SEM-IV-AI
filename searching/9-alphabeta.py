def alpha_beta(tree, depth, alpha, beta, maximizing):

    # Terminal node
    if depth == 0:
        return tree

    if maximizing:

        best = float("-inf")

        for child in tree:

            value = alpha_beta(
                child,
                depth - 1,
                alpha,
                beta,
                False
            )

            best = max(best, value)
            alpha = max(alpha, best)

            # Beta cutoff
            if beta <= alpha:
                break

        return best

    else:

        best = float("inf")

        for child in tree:

            value = alpha_beta(
                child,
                depth - 1,
                alpha,
                beta,
                True
            )

            best = min(best, value)
            beta = min(beta, best)

            # Alpha cutoff
            if beta <= alpha:
                break

        return best


tree = [
    [3, 5],
    [2, 9]
]

depth = 2

result = alpha_beta(
    tree,
    depth,
    float("-inf"),
    float("inf"),
    True
)

print("Best value:", result)