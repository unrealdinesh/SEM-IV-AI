from itertools import permutations


def word_to_number(word, mapping):

    number = 0

    for letter in word:
        number = number * 10 + mapping[letter]

    return number


def cryptarithmetic(word1, word2, result):

    # Get unique letters
    letters = set(word1 + word2 + result)

    # More than 10 unique letters is impossible
    if len(letters) > 10:
        print("Too many unique letters.")
        return

    letters = list(letters)

    # Letters at the beginning cannot be zero
    leading = {
        word1[0],
        word2[0],
        result[0]
    }

    # Try digit combinations
    for digits in permutations(range(10), len(letters)):

        mapping = dict(zip(letters, digits))

        # Leading letters cannot be zero
        if any(mapping[letter] == 0 for letter in leading):
            continue

        num1 = word_to_number(word1, mapping)
        num2 = word_to_number(word2, mapping)
        num_result = word_to_number(result, mapping)

        # Check equation
        if num1 + num2 == num_result:

            print("\nSolution:")
            print(word1, "=", num1)
            print(word2, "=", num2)
            print(result, "=", num_result)

            print("\nMapping:")

            for letter, digit in mapping.items():
                print(letter, "=", digit)

            return

    print("No solution found.")


# ---- Take words and result as input ----
word1 = input("Enter word 1 (e.g. SEND): ").strip().upper()
word2 = input("Enter word 2 (e.g. MORE): ").strip().upper()
result = input("Enter result word (e.g. MONEY): ").strip().upper()

cryptarithmetic(word1, word2, result)




# Example usage:
# from itertools import permutations


# def cryptarithmetic():

#     letters = "SENDMORY"

#     # Try every possible digit assignment
#     for digits in permutations(range(10), len(letters)):

#         mapping = dict(zip(letters, digits))

#         # Leading letters cannot be zero
#         if mapping["S"] == 0 or mapping["M"] == 0:
#             continue

#         SEND = (
#             mapping["S"] * 1000 +
#             mapping["E"] * 100 +
#             mapping["N"] * 10 +
#             mapping["D"]
#         )

#         MORE = (
#             mapping["M"] * 1000 +
#             mapping["O"] * 100 +
#             mapping["R"] * 10 +
#             mapping["E"]
#         )

#         MONEY = (
#             mapping["M"] * 10000 +
#             mapping["O"] * 1000 +
#             mapping["N"] * 100 +
#             mapping["E"] * 10 +
#             mapping["Y"]
#         )

#         if SEND + MORE == MONEY:

#             print("Solution:")
#             print("SEND  =", SEND)
#             print("MORE  =", MORE)
#             print("MONEY =", MONEY)

#             print("\nMapping:")

#             for letter, digit in mapping.items():
#                 print(letter, "=", digit)

#             return


# cryptarithmetic()