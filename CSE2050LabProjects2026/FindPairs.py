# CSE 2050 Gradescope Lab 2 / Module 2, Alondra Martinez & Isabella Thomas (lab partners)

def find_pairs_naive(lst, target):
    """ A naive function that finds all pairs of integers in the input list that add up to the target integer.
    Time complexity: O(n^2)
    """
    pairs = set()                           
    for i in range(len(lst)):               
        for j in range(i+1, len(lst)):      
            if lst[i] + lst[j] == target:   
                pairs.add((lst[i], lst[j])) 
    return pairs                            
                                            

def find_pairs_opt(lst, target):
    """Uses a set for O(1) membership testing
    Time complexity: O(n)"""
    # Create empty set to store the pairs we find
    pairs = set()
    # Create empty set to keep track of numbers we've already seen
    seen = set()
    
    # Go through each number in the list
    for num in lst:
        # Calculate what number we need to add to num to get target
        complement = target - num
        # Check if we've already seen that number
        if complement in seen:
            # If we have, we found a pair! Add it to our results
            pairs.add((complement, num))
        # Add current number to seen so we can find it later
        seen.add(num)
    
    # Return all the pairs we found
    return pairs