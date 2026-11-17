# Write a program to implement the concept of part of speech tag (POS).

# 1. closed-class word sets(words whose POS rarely changes)
DETERMINERS = {"the", "a", "an", "this", "that", "these", "those"}
PRONOUNS = {"i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us", "them"}
PREPOSITIONS = {"in", "on", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "over"}
CONJUNCTIONS = {"and", "but", "or", "so", "because", "yet", "although"}
HELPING_VERBS = {"is", "am", "are", "was", "were", "be", "being", "been", "has", "have", "had", "do", "does", "did", "can", "could", "will", "would", "should"}
def pos_tag_word(word, is_first_word=False):
    """
    Assigns a POS tag to a single word using heuristic rules.
    """
    clean_word = word.strip(".,!?;:\"'()").lower()
    # Rule 1: Check if the word is numeric
    if clean_word.isdigit():
        return "NUM"
    # Rule 2: Closed-class word lookups
    if clean_word in DETERMINERS:
        return "DET"
    if clean_word in PRONOUNS:
        return "PRON"
    if clean_word in PREPOSITIONS:
        return "PREP"
    if clean_word in CONJUNCTIONS:
        return "CONJ"
    if clean_word in HELPING_VERBS:
        return "VERB"
    # Rule 3: Proper Nouns (starts with capital letter, and not the first word of sentence)
    if not is_first_word and word[0].isupper():
        return "PROPN"
    # Rule 4: Suffix-based morphological rules
    # Adverbs
    if clean_word.endswith("ly"):
        return "ADV"
    # Verbs
    if clean_word.endswith(("ing", "ed")):
        return "VERB"
    # Adjectives
    if clean_word.endswith(("ful", "able", "ive", "ous", "ish", "al", "less")):
        return "ADJ"
    # Nouns
    if clean_word.endswith(("tion", "ment", "ness", "ity", "ship", "er", "or", "ist")):
        return "NOUN"
    # Plural nouns
    if clean_word.endswith("s") and not clean_word.endswith("ss"):
        return "NOUN"
    # Rule 5: Default fallback
    return "NOUN"
def pos_tag_sentence(sentence):
    """
    Tokenizes a sentence and tags each word with its POS.
    """
    tokens = sentence.split()
    tagged_sentence = []
    for i, token in enumerate(tokens):
        tag = pos_tag_word(token, is_first_word=(i == 0))
        # Keep clean token alongside its tag
        clean_token = token.strip(".,!?;:\"'()")
        tagged_sentence.append((clean_token, tag))
    return tagged_sentence
# --- Testing and Demonstration ---
if __name__ == "__main__":
    sentences = [
        "The quick brown fox jumps over the lazy dog.",
        "John is running quickly because he has an important meeting."
    ]
    for sent in sentences:
        print(f"\nSentence: {sent}")
        tags = pos_tag_sentence(sent)
        print("-" * 40)
        print(f"{'Word':<15} | {'POS Tag'}")
        print("-" * 40)
        for word, tag in tags:
            print(f"{word:<15} | {tag}")