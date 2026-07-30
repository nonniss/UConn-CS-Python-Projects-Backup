# CSE 2050 Gradescope Lab 1 / Module 1, Alondra Martinez

def is_anagram(word1, word2):
    """
    Returns True if word1 and word2 are anagrams, False otherwise.
    Anagrams are words with the same letters in different orders.
    """
    # if we sort both words and they're the same, then they're anagrams
    # sorted() puts the letters in alphabetical order
    return sorted(word1) == sorted(word2)