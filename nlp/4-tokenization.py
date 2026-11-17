# Write a program to implement the concept of tokenization.

# Titles that are never sentence terminators
TITLES = {"dr.", "mr.", "mrs.", "ms.", "prof.", "sr.", "jr."}

# General abbreviations
ABBREVIATIONS = {"u.s.", "u.s.a.", "u.k.", "e.g.", "i.e.", "etc.", "vs."}


def sentence_tokenize(text):
    """
    Splits a paragraph into individual sentences while respecting abbreviations.
    """
    raw_words = text.strip().split()
    sentences = []
    current_sentence = []

    for i, word in enumerate(raw_words):
        current_sentence.append(word)

        # Check if the word ends with sentence-terminating punctuation (. ? !)
        if word.endswith((".", "?", "!")):
            # 1. Titles like 'Dr.' or 'Mr.' never end a sentence
            if word.lower() in TITLES:
                continue

            # 2. Decimal numbers (e.g., 3.14) do not end a sentence
            if any(char.isdigit() for char in word) and "." in word[:-1]:
                continue

            # 3. For general abbreviations like 'U.S.A.', check if the next word starts with a capital letter
            if word.lower() in ABBREVIATIONS:
                # If there's a next word and it does NOT start with a capital letter, continue
                if i + 1 < len(raw_words) and not raw_words[i + 1][0].isupper():
                    continue

            # Complete sentence found
            sentences.append(" ".join(current_sentence))
            current_sentence = []

    # Append any remaining words as the final sentence
    if current_sentence:
        sentences.append(" ".join(current_sentence))

    return sentences


def word_tokenize(sentence):
    """
    Tokenizes a sentence into words and punctuation marks.
    Handles contractions (e.g., don't -> don, 't) and decimals (e.g., 3.14).
    """
    tokens = []
    current_token = ""
    i = 0
    n = len(sentence)

    while i < n:
        char = sentence[i]

        # 1. Skip whitespace
        if char.isspace():
            if current_token:
                tokens.append(current_token)
                current_token = ""
            i += 1
            continue

        # 2. Handle punctuation
        if char in ".,!?;:\"'()[]{}":
            # Preserve decimal numbers (e.g., 3.14)
            if char == "." and current_token.isdigit() and (i + 1 < n and sentence[i + 1].isdigit()):
                current_token += char
                i += 1
                continue

            # Separate contractions (e.g., don't -> don, 't)
            if char == "'" and current_token.isalpha() and (i + 1 < n and sentence[i + 1].isalpha()):
                tokens.append(current_token)
                current_token = "'"
                i += 1
                continue

            # Flush any accumulated word token
            if current_token:
                tokens.append(current_token)
                current_token = ""

            # Add punctuation as an independent token
            tokens.append(char)
            i += 1
            continue

        # 3. Regular alphanumeric character
        current_token += char
        i += 1

    # Flush the last token if present
    if current_token:
        tokens.append(current_token)

    return tokens


# --- Demonstration & Testing ---
if __name__ == "__main__":
    sample_text = (
        "Hello there! Dr. Smith bought 3.14 acres of land in the U.S.A. "
        "Don't you think that's amazing? Yes, it is."
    )

    print("=== Original Text ===")
    print(sample_text)

    print("\n=== 1. Sentence Tokenization ===")
    sentences = sentence_tokenize(sample_text)
    for idx, sentence in enumerate(sentences, 1):
        print(f"Sentence {idx}: {sentence}")

    print("\n=== 2. Word Tokenization ===")
    for idx, sentence in enumerate(sentences, 1):
        tokens = word_tokenize(sentence)
        print(f"Sentence {idx} Tokens: {tokens}")
