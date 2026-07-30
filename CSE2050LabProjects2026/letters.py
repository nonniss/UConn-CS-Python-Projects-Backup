# CSE 2050 Gradescope Lab 1 / Module 1, Alondra Martinez

import string

def count_letters(file):
    """
    Counts how many times each letter appears in a file.
    Only counts lowercase letters a-z, ignores everything else.
    Returns a dictionary with letters as keys and counts as values.
    """
    # make an empty dictionary to store the counts
    letter_counts = {}
    
    # open the file
    f = open(file)
    
    # go through each line in the file
    for line in f:
        # go through each character in the line
        for char in line:
            # make it lowercase so 'A' and 'a' count as the same
            char = char.lower()
            
            # only count it if it's a letter (a-z)
            if char in string.ascii_lowercase:
                # if we've seen this letter before, add 1 to the count
                if char in letter_counts:
                    letter_counts[char] += 1
                # if this is the first time, set it to 1
                else:
                    letter_counts[char] = 1
    
    # close the file
    f.close()
    
    # return the dictionary
    return letter_counts