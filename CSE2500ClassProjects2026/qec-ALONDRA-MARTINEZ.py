"""
🔮 Quantum Error Correction - Starter Code
==========================================

Complete each exercise by replacing 'pass' or 'None' with your code.
Run this file to test your solutions!

Remember: XOR in Python is the ^ operator
    0 ^ 0 = 0  (same)
    0 ^ 1 = 1  (different)
    1 ^ 0 = 1  (different)
    1 ^ 1 = 0  (same)
"""


# ============================================================================
# EXERCISE 1: The Encoder
# ============================================================================
# Goal: Make three copies of a bit
# Example: encode(1) should return [1, 1, 1]

def encode(bit):
    """
    Encode a single bit by making three copies.
    
    Args:
        bit: An integer, either 0 or 1
    
    Returns:
        A list of three integers, all copies of the input bit
    """
    # just put the same bit 3 times into a list
    encoded_bit = [bit, bit, bit]
    return encoded_bit


# ============================================================================
# EXERCISE 2: The Bit Flipper
# ============================================================================
# Goal: Flip one bit at a given position
# Hint: To flip a bit, XOR it with 1 (e.g., bit ^ 1)

def flip_bit(codeword, position):
    """
    Flip the bit at the given position.
    
    Args:
        codeword: A list of three bits, e.g., [1, 1, 1]
        position: Which bit to flip (0, 1, or 2)
    
    Returns:
        A new list with one bit flipped
    """
    # Make a copy so we don't modify the original
    result = codeword.copy()
    
    # XOR with 1 flips the bit (0 becomes 1, 1 becomes 0)
    result[position] = result[position] ^ 1
    
    return result


# ============================================================================
# EXERCISE 3: The Syndrome Calculator ⭐ (The Magic Part!)
# ============================================================================
# Goal: Compute the syndrome using XOR
#   s0 = bit0 XOR bit1  (are bits 0 and 1 the same?)
#   s1 = bit1 XOR bit2  (are bits 1 and 2 the same?)

def compute_syndrome(codeword):
    """
    Compute the error syndrome of a codeword.
    
    Args:
        codeword: A list of three bits, e.g., [1, 0, 1]
    
    Returns:
        A tuple (s0, s1) representing the syndrome
    """
    # XOR tells us if two bits are different (result is 1) or same (result is 0)
    s0 = codeword[0] ^ codeword[1]
    s1 = codeword[1] ^ codeword[2]
    
    return (s0, s1)


# ============================================================================
# EXERCISE 4: The Syndrome Decoder
# ============================================================================
# Goal: Use the syndrome to find which bit has the error
#
# Decoder Ring:
#   (0, 0) → No error (return None)
#   (1, 0) → Error in bit 0 (return 0)
#   (1, 1) → Error in bit 1 (return 1)
#   (0, 1) → Error in bit 2 (return 2)

def find_error(syndrome):
    """
    Given a syndrome, return which bit has the error.
    
    Args:
        syndrome: A tuple like (0, 1)
    
    Returns:
        The position of the error (0, 1, or 2), or None if no error
    """
    s0, s1 = syndrome
    
    # check each possible syndrome pattern from the decoder ring
    if s0 == 0 and s1 == 0:
        return None  # no error happened
    elif s0 == 1 and s1 == 0:
        return 0     # bit 0 is wrong
    elif s0 == 1 and s1 == 1:
        return 1     # bit 1 is wrong
    elif s0 == 0 and s1 == 1:
        return 2     # bit 2 is wrong


# ============================================================================
# EXERCISE 5: The Error Corrector
# ============================================================================
# Goal: Detect and correct a single-bit error
# Steps: 1) Compute syndrome  2) Find error  3) Flip the bad bit

def correct_error(codeword):
    """
    Detect and correct a single-bit error in a codeword.
    
    Args:
        codeword: A list of three bits, possibly with one error
    
    Returns:
        A tuple (corrected_codeword, error_position)
        error_position is None if no error was found
    """
    # Step 1: Compute the syndrome
    syndrome = compute_syndrome(codeword)
    
    # Step 2: Find error position
    error_pos = find_error(syndrome)
    
    # Step 3: Make a copy and fix it (if needed)
    corrected = codeword.copy()
    
    if error_pos is not None:
        # flip the bad bit back to what it should be
        corrected = flip_bit(corrected, error_pos)
    
    return (corrected, error_pos)


# ============================================================================
# EXERCISE 6: The Decoder
# ============================================================================
# Goal: Extract the original bit from the codeword
# Since all bits should be the same, just return any one of them!

def decode(codeword):
    """
    Decode a codeword back to a single bit.
    
    Args:
        codeword: A list of three identical bits
    
    Returns:
        The original bit (0 or 1)
    """
    # all three bits should be the same so just grab the first one
    return codeword[0]


# ============================================================================
# EXERCISE 7: Full Simulation (Already written for you!)
# ============================================================================
# Just make sure your other functions work, then run this!

def full_simulation(original_bit, error_position):
    """
    Run a complete error correction simulation.
    """
    print(f"\n{'='*50}")
    print(f" Original bit: {original_bit}")
    
    # Step 1: Encode
    encoded = encode(original_bit)
    print(f" Step 1 - Encoded: {encoded}")
    
    # Step 2: Error strikes!
    corrupted = flip_bit(encoded, error_position)
    print(f" Step 2 - After error at position {error_position}: {corrupted}")
    
    # Step 3: Compute syndrome
    syndrome = compute_syndrome(corrupted)
    print(f" Step 3 - Syndrome: {syndrome}")
    
    # Step 4: Correct the error
    corrected, detected_pos = correct_error(corrupted)
    print(f" Step 4 - Corrected: {corrected} (found error at position {detected_pos})")
    
    # Step 5: Decode
    recovered = decode(corrected)
    print(f" Step 5 - Recovered bit: {recovered}")
    
    # Check if successful
    success = (recovered == original_bit)
    if success:
        print(f"\n✅ SUCCESS! Original bit {original_bit} recovered perfectly!")
    else:
        print(f"\n❌ FAILED! Got {recovered} but expected {original_bit}")
    print(f"{'='*50}")
    
    return success



# ============================================================================
# TEST RUNNER
# ============================================================================

def run_tests():
    """Run all tests to check your solutions."""
    
    print("\n" + "="*60)
    print("🧪 RUNNING TESTS")
    print("="*60)
    
    all_passed = True
    
    # Test Exercise 1
    print("\n📝 Testing Exercise 1: encode()")
    try:
        assert encode(0) == [0, 0, 0], "encode(0) should return [0, 0, 0]"
        assert encode(1) == [1, 1, 1], "encode(1) should return [1, 1, 1]"
        print("   ✅ Exercise 1 passed!")
    except AssertionError as e:
        print(f"   ❌ Exercise 1 failed: {e}")
        all_passed = False
    except Exception as e:
        print(f"   ❌ Exercise 1 error: {e}")
        all_passed = False
    
    # Test Exercise 2
    print("\n📝 Testing Exercise 2: flip_bit()")
    try:
        assert flip_bit([0, 0, 0], 0) == [1, 0, 0], "Should flip bit 0"
        assert flip_bit([0, 0, 0], 1) == [0, 1, 0], "Should flip bit 1"
        assert flip_bit([0, 0, 0], 2) == [0, 0, 1], "Should flip bit 2"
        assert flip_bit([1, 1, 1], 1) == [1, 0, 1], "Should flip bit 1"
        print("   ✅ Exercise 2 passed!")
    except AssertionError as e:
        print(f"   ❌ Exercise 2 failed: {e}")
        all_passed = False
    except Exception as e:
        print(f"   ❌ Exercise 2 error: {e}")
        all_passed = False
    
    # Test Exercise 3
    print("\n📝 Testing Exercise 3: compute_syndrome()")
    try:
        assert compute_syndrome([0, 0, 0]) == (0, 0), "No error should give (0, 0)"
        assert compute_syndrome([1, 1, 1]) == (0, 0), "No error should give (0, 0)"
        assert compute_syndrome([1, 0, 0]) == (1, 0), "Error in bit 0"
        assert compute_syndrome([0, 1, 0]) == (1, 1), "Error in bit 1"
        assert compute_syndrome([0, 0, 1]) == (0, 1), "Error in bit 2"
        print("   ✅ Exercise 3 passed!")
    except AssertionError as e:
        print(f"   ❌ Exercise 3 failed: {e}")
        all_passed = False
    except Exception as e:
        print(f"   ❌ Exercise 3 error: {e}")
        all_passed = False
    
    # Test Exercise 4
    print("\n📝 Testing Exercise 4: find_error()")
    try:
        assert find_error((0, 0)) == None, "(0,0) means no error"
        assert find_error((1, 0)) == 0, "(1,0) means error in bit 0"
        assert find_error((1, 1)) == 1, "(1,1) means error in bit 1"
        assert find_error((0, 1)) == 2, "(0,1) means error in bit 2"
        print("   ✅ Exercise 4 passed!")
    except AssertionError as e:
        print(f"   ❌ Exercise 4 failed: {e}")
        all_passed = False
    except Exception as e:
        print(f"   ❌ Exercise 4 error: {e}")
        all_passed = False
    
    # Test Exercise 5
    print("\n📝 Testing Exercise 5: correct_error()")
    try:
        c, p = correct_error([1, 0, 0])
        assert c == [0, 0, 0] and p == 0, "Should fix error in bit 0"
        c, p = correct_error([1, 0, 1])
        assert c == [1, 1, 1] and p == 1, "Should fix error in bit 1"
        c, p = correct_error([0, 0, 1])
        assert c == [0, 0, 0] and p == 2, "Should fix error in bit 2"
        c, p = correct_error([1, 1, 1])
        assert c == [1, 1, 1] and p == None, "No error to fix"
        print("   ✅ Exercise 5 passed!")
    except AssertionError as e:
        print(f"   ❌ Exercise 5 failed: {e}")
        all_passed = False
    except Exception as e:
        print(f"   ❌ Exercise 5 error: {e}")
        all_passed = False
    
    # Test Exercise 6
    print("\n📝 Testing Exercise 6: decode()")
    try:
        assert decode([0, 0, 0]) == 0, "Should decode to 0"
        assert decode([1, 1, 1]) == 1, "Should decode to 1"
        print("   ✅ Exercise 6 passed!")
    except AssertionError as e:
        print(f"   ❌ Exercise 6 failed: {e}")
        all_passed = False
    except Exception as e:
        print(f"   ❌ Exercise 6 error: {e}")
        all_passed = False
    
    # Summary
    print("\n" + "="*60)
    if all_passed:
        print(" ALL TESTS PASSED! ")
        print("="*60)
        
        # Run full simulation
        print("\n🔮 RUNNING FULL SIMULATION 🔮")
        sim_passed = True
        for bit in [0, 1]:
            for pos in [0, 1, 2]:
                if not full_simulation(bit, pos):
                    sim_passed = False
        
        if sim_passed:
            print("\n" + "="*25)
            print("\n   CONGRATULATIONS!")
            print("   You've mastered quantum error correction!")
            print("\n   💡 THE AHA MOMENT:")
            print("   You found and fixed errors WITHOUT ever")
            print("   asking what each bit's value was!")
            print("\n   This is how real quantum")
            print("   computers protect their data!")
            print("\n" + "="*25)
    else:
        print("❌ Some tests failed. Keep working on it!")
        print("="*60)
    
    return all_passed


# ============================================================================
# REFLECTION QUESTIONS
# ============================================================================
"""
Answer these questions after completing the exercises:

1. Why can't we just look at each qubit to check if it's correct?

   YOUR ANSWER:
   Qubits aren't like regular bits. They can be in a superposition, 
   meaning kind of 0 and 1 at the same time, and the second you try to measure
   one it just collapses. It picks a state and the quantum information is gone.
   So if you tried to check your qubits directly to see if they got corrupted,
   you'd end up destroying the data in the process. That's the whole reason we
   need the syndrome approach, to catch errors without ever actually reading
   what's stored.


2. What does the syndrome (0, 0) tell us? Why is this useful?

   YOUR ANSWER:
   It means no error was found. When both XOR comparisons come back 0, all the
   bits are agreeing with each other so nothing got flipped. That's actually
   really useful because it means you can skip the correction step entirely and
   just decode right away. You're not doing unnecessary work on data that's
   already fine.


3. Could this code fix TWO errors? Why or why not?

   YOUR ANSWER:
   No, it can't. This only works for a single flipped bit. If two bits get
   flipped the syndrome gets confused and actually points at the wrong location.
   For example, say you have [1, 1, 1] and bits 0 and 2 both flip to give you [0, 1, 0].
   The syndrome comes out (1, 1) which means "bit 1 is wrong" but bit 1 is
   literally the only one that's still correct. So you'd flip bit 1 and end up
   with [0, 0, 0] which is completely wrong. You'd need more redundant bits to
   handle two errors.


4. Why do you think XOR is so important in error correction?

   YOUR ANSWER:
   It's kind of perfect for this because it answers exactly one question: are
   these two bits the same or different? And it does that without telling you
   what either bit actually is. That's the whole trick with quantum error
   correction, you can't look at the data, but XOR lets you compare without
   looking. Also the fact that XORing something twice gets you back to the
   original is really convenient, it's how flipping a bit with ^ 1 is reversible.

"""


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    # Run all tests
    run_tests()
    
    # Uncomment the line below to try the bonus challenge!
    # bonus_two_errors()