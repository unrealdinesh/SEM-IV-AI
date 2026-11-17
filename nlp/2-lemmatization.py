# Write a program to implement the concept of lemmatization.
IRREGULAR_LEMMAS = {
    # Verbs
    "went": "go",
    "gone": "go",
    "ran": "run",
    "ate": "eat",
    "eaten": "eat",
    "saw": "see",
    "seen": "see",
    "bought": "buy",
    "was": "be",
    "were": "be",
    "is": "be",
    "are": "be",
    "am": "be",
    # Nouns
    "children": "child",
    "feet": "foot",
    "teeth": "tooth",
    "geese": "goose",
    "mice": "mouse",
    "people": "person",
    # Adjectives
    "better": "good",
    "best": "good",
    "worse": "bad",
    "worst": "bad"
}

def lemmatize_word(word, pos="n"):
    """
    Lemmatizes a word based on its Part of Speech (POS):
    pos: 'n' for Noun (default), 'v' for Verb, 'a' for Adjective
    """
    word = word.lower().strip()
    # Step 1: Check irregular dictionary lookup
    if word in IRREGULAR_LEMMAS:
        return IRREGULAR_LEMMAS[word]
    # Step 2: Handle VERBS (pos='v')
    if pos == "v":
        if word.endswith("ing"):
            base = word[:-3]
            # Handling e-drop (e.g., 'dancing' -> 'dance', 'caring' -> 'care')
            if len(base) >= 2 and base + "e" in ["dance", "care", "make", "take", "write"]:
                return base + "e"
            # Handling doubled consonant (e.g., 'running' -> 'run', 'swimming' -> 'swim')
            if len(base) >= 3 and base[-1] == base[-2]:
                return base[:-1]
            return base
        if word.endswith("ed"):
            base = word[:-2]
            if base.endswith("i"):  # 'cried' -> 'cry'
                return base[:-1] + "y"
            if len(base) >= 2 and base + "e" in ["dance", "care", "like", "bake"]:
                return base + "e"
            if len(base) >= 3 and base[-1] == base[-2]:
                return base[:-1]
            return base
    # Step 3: Handle NOUNS (pos='n')
    elif pos == "n":
        if word.endswith("ves"):  # 'leaves' -> 'leaf', 'wolves' -> 'wolf'
            return word[:-3] + "f"
        if word.endswith("ies"):  # 'parties' -> 'party'
            return word[:-3] + "y"
        if word.endswith("es"):   # 'boxes' -> 'box', 'dishes' -> 'dish'
            return word[:-2]
        if word.endswith("s") and not word.endswith("ss"): # 'cats' -> 'cat'
            return word[:-1]
    # Step 4: Handle ADJECTIVES (pos='a')
    elif pos == "a":
        if word.endswith("est"):
            return word[:-3]
        if word.endswith("er"):
            return word[:-2]
    # Default fallback
    return word
    
# --- Demonstration & Comparison with Stemming ---
if __name__ == "__main__":
    test_cases = [
        ("went", "v"),
        ("better", "a"),
        ("children", "n"),
        ("leaves", "n"),
        ("dancing", "v"),
        ("running", "v"),
        ("parties", "n"),
        ("boxes", "n")
    ]
    print(f"{'Word':<12} | {'POS':<6} | {'Lemma'}")
    print("-" * 32)
    for word, pos in test_cases:
        pos_label = "Verb" if pos == "v" else ("Noun" if pos == "n" else "Adj")
        print(f"{word:<12} | {pos_label:<6} | {lemmatize_word(word, pos)}")