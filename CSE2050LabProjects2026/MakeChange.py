#######################
# Your Name: Alondra Martinez
# Your Collaborator Name: Isabella Thomas (lab partner)
#######################

def dpMakeChange(coins, amount):
    """
    Find minimum number of coins needed to make a given amount.
    
    Args:
        coins: List of available coin denominations
        amount: Target amount to make change for
        
    Returns:
        Minimum number of coins needed or -1 if impossible
    """

    # list to store answers to subproblems
    # float('inf') means "not possible yet" for everything except 0
    minCoins = [float('inf')] * (amount + 1)
    minCoins[0] = 0  # base case: 0 coins needed to make 0 cents

    # for each amount from 1 to amount, find the min coins needed
    for cents in range(1, amount + 1):
        for c in coins:
            if cents >= c and minCoins[cents - c] != float('inf'):
                minCoins[cents] = min(minCoins[cents - c] + 1, minCoins[cents])

    # if still inf, we couldn't make that amount
    if minCoins[amount] == float('inf'):
        return -1

    return minCoins[amount]


def max_specific_coin(coins, amount, target_coin):
    """
    Make change using maximum possible target coins while minimizing total coins.
    
    Args:
        coins: List of coin denominations (e.g., [1, 5, 10, 25])
        amount: Target amount to make change for (e.g., 30 cents)
        target_coin: The specific coin denomination to maximize (e.g., 25)
        
    Returns:
        Number of target coins used or -1 if impossible
    """

    # step 1: make sure the target coin is actually in our coin list
    if target_coin not in coins:
        return -1

    # step 2: separate target coin from the other coins
    other_coins = [c for c in coins if c != target_coin]

    # step 3: figure out the max number of target coins we could use
    max_possible = amount // target_coin

    # step 4: try from max down to 0, return the first one that works
    for num_target in range(max_possible, -1, -1):
        remaining = amount - (num_target * target_coin)

        # if nothing left over, this works perfectly
        if remaining == 0:
            return num_target

        # if we have other coins, try to make the remaining amount with them
        if other_coins:
            result = dpMakeChange(other_coins, remaining)
            if result != -1:
                return num_target  # found a valid solution!

    # step 5: no solution found
    return -1