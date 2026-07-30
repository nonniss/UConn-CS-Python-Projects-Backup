# Alondra Martinez
# Homework 2 - solve_puzzle.py 
# I apologize for the delay in submitting this assignment. I had some unexpected personal issues that came up. It won't happen again.

def solve_puzzle(board):
    """
    Determines if a board puzzle is solvable.
    Args:    board (list): A list of non-negative integers representing the board.
                          Each number indicates how many tiles you can move.
    Returns: bool: True if the puzzle is solvable, False otherwise.
    Examples:
        >>> solve_puzzle([3, 6, 4, 1, 3, 4, 2, 0])
        True
        >>> solve_puzzle([3, 4, 1, 2, 0])
        False
    """
    # Handle edge cases
    if not _is_valid_board(board):
        return False
    
    # Start recursive search with memoization 
    memo = {}
    return _solve_puzzle_helper(board, 0, memo)

def _is_valid_board(board):
    """
    Checks if the board is valid and potentially solvable.
    Args: board (list): The game board.  
    Returns: bool: True if the board is valid and potentially solvable, False otherwise.
    """
    # if the board is empty there's nothing to solve
    if not board:
        return False
    # if theres only one tile, we need to be able to move to count as solved
    if len(board) == 1:
        return board[0] > 0
    # if the first tile is 0 we cant move anywhere so its impossible
    if board[0] == 0:
        return False
    # otherwise the board looks ok
    return True

def _solve_puzzle_helper(board, position, memo):
    """
    Recursively explores paths to determine if the destination can be reached.
    This function implements a recursive solution using memoization.
    Args:
        board (list): The game board.
        position (int): Current position on the board.
        memo (dict): A dictionary to store memoized results and visited status.    
    Returns: bool: True if the destination can be reached, False otherwise.
    """
    if position in memo:
        if memo[position] is None:  # We're in a cycle
            return False
        return memo[position]
    
    # if we made it to the last tile we win
    if position == len(board) - 1:
        memo[position] = True
        return True
    
    # if the current tile is 0 we are stuck
    if board[position] == 0:
        memo[position] = False
        return False

    # Mark this position as visited, but not yet solved
    memo[position] = None  

    # figure out how many steps we can take from here
    # using abs() because some tiles have negative numbers but they work the same way
    steps = abs(board[position])

    # calculate where clockwise and counterclockwise land us
    # the % wraps around so we stay on the board
    cw = (position + steps) % len(board)
    ccw = (position - steps) % len(board)

    # try both directions and see if either one works
    cw_result = _solve_puzzle_helper(board, cw, memo)
    ccw_result = _solve_puzzle_helper(board, ccw, memo)
    result = cw_result or ccw_result

    # save result so we dont recalculate this position again
    memo[position] = result
    return result