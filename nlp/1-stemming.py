# Write a program to implement the concept of stemming.
def stem_word(word):
    """Stems a single word using heuristic suffix-stripping rules."""
    word = word.lower().strip()

    # Guard: don't stem very short words(like is, as, the, sing)
    if len(word) <= 3:
        return word

    # Rule 1: Handle '-ies', replace with 'y'
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"

    # Rule 2: Handle '-sses', reduce to '-ss'
    if word.endswith("sses"):
        return word[:-2]

    # Rule 3: Words ending in '-ss' should't have stripped (like boss, pass)
    if word.endswith("ss"):
        return word

    # Rule 4: Handle common multi-letter derivational suffixes
    suffixes = ["ational", "tional", "ization", "ment", "ness", "ful", "ing", "est", "ed", "ly", "es", "s"]

    for suffix in suffixes:
        if word.endswith(suffix):
            stem = word[:-len(suffix)]
            
            if len(stem) >= 3:
                # cleanup: handles double consonants(eg: running -> runn -> run)
                if len(stem) >=3 and stem[-1] == stem[-2] and stem[-1] not in "lsz":
                    stem = stem[:-1]
                return stem
    
    # if no rule matched, returning original word
    return word

    
def stem_sentence(sentence):
    """
    Tokenizes a sentence by spaces and stems each word
    """
    words = sentence.split()
    stemmed_words = []

    for w in words:
        # strip common punctuation attached to words
        clean_word = w.strip(".,!?;:\"")
        stemmed_words.append(stem_word(clean_word))

    return " ".join(stemmed_words)

# --- Demonstration & Testing ---
if __name__ == "__main__":
    test_words = [
        "playing", "played", "plays",
        "running", "swimming",
        "parties", "crying",
        "quickly", "kindness", "treatment",
        "caresses", "boss", "sing"
    ]
    print(f"{'Original Word':<15} -> {'Stemmed Word'}")
    print("-" * 30)
    for word in test_words:
        print(f"{word:<15} -> {stem_word(word)}")
    print("\n--- Sentence Stemming Example ---")
    sample_text = "The quick brown foxes were jumping and playing happily in the fields."
    print("Original :", sample_text)
    print("Stemmed  :", stem_sentence(sample_text))