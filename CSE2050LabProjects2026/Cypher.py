# Your Name: Alondra Martinez
# Gradescope HW Assignment 1 

def cypher_naive(msg, shift=0, offset=0):
    """Encrypts a message by shifting letters according to ascii value, reversing the string, then
    offsetting the message.
    Time complexity: O(n^2)
    """
    encrypted_str = ''                         

    # Reverse and Shift (SLOW - strings are immutable, so we keep rewriting the string)
    for char in msg:
        encrypted_str = chr(ord(char)+shift) + encrypted_str

    # Offset
    encrypted_str = encrypted_str[offset:] + encrypted_str[0:offset]

    return encrypted_str


def cypher_opt(msg, shift=0, offset=0):
    """Encrypts a message by shifting letters according to ascii value, reversing the string, then
    offsetting message.
    Time complexity: O(n)
    """
    # Setup - use a list so we can build it without rewriting the whole string each time
    letters = []

    # Shift each character and add to list
    for char in msg:
        letters.append(chr(ord(char) + shift))

    # Reverse the list (O(n), done in place)
    letters.reverse()

    # Offset - use modulo so it wraps around if offset > length
    if len(letters) > 0:
        offset = offset % len(letters)
    letters = letters[offset:] + letters[:offset]

    # Convert list back to string and return
    return ''.join(letters)


def time_fn(fn, *args, n_trials=5):
    """Returns minum time to run fn(*args)"""
    t_min = float('inf')

    for i in range(n_trials):
        start = time.perf_counter()
        fn(*args)
        t_run = time.perf_counter()-start
        if t_run < t_min: t_min = t_run

    return t_min

if __name__ == '__main__':
    import time
    import random

    fns = [cypher_naive, cypher_opt]

    print("="*40)
    print(f"{'n':10}", end='')
    for fn in fns:
        print(f"{fn.__name__:15}", end='')
    print()
    print("-"*40)

    for i in range(1, 11):
            n = int(i*10000)
            print(f"{n:<10}", end='')
            msg = ''.join([chr(random.randint(0, 127)) for i in range(n)])
            for fn in fns:
                print(f"{1000*time_fn(fn, msg, 1, 1):<15.4f}", end='')
            print()

    print("-"*40)