# CSE 2050 Gradescope Lab 2 / Module 2, Alondra Martinez & Isabella Thomas (lab partners)

import time

def time_function(func, args, n_trials=1):
    """Times how long it takes to run a function
    
    Parameters:
        func - the function we want to time
        args - the input to give to the function
        n_trials - how many times to run it (default is 1)
    
    Returns:
        The average time it took in seconds
    """
    # Record what time it is when we start
    start = time.time()
    
    # Run the function n_trials times
    for i in range(n_trials):
        func(args)
    
    # Record what time it is when we finish
    end = time.time()
    
    # Calculate how much time passed
    total_time = end - start
    
    # Calculate the average time per trial
    average_time = total_time / n_trials
    
    # Return the average time
    return average_time


if __name__ == '__main__':
    # Some tests to see if time_function works
    def test_func(L):
        for item in L:
            item *= 2

    L1 = [i for i in range(10**5)]
    t1 = time_function(test_func, L1)

    L2 = [i for i in range(10**6)] # should be 10x slower to operate on every item
    t2 = time_function(test_func, L2)

    print("t(L1) = {:.3g} ms".format(t1*1000))
    print("t(L2) = {:.3g} ms".format(t2*1000))