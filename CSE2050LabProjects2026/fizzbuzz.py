###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1:                                                             #
# Collaborator 2:                                                             #
# Collaborator 3:                                                             #
###############################################################################

# CSE 2050 Gradescope Lab 1 / Module 1, Alondra Martinez

def fizzbuzz(start, finish):
    """
    Prints numbers from start to finish, but replaces some with fizz/buzz.
    Numbers divisible by 3 or containing 3 print 'fizz'.
    Numbers divisible by 5 or containing 5 print 'buzz'.
    Numbers that meet both conditions print 'fizzbuzz'.
    """
    # go through all the numbers from start to finish
    for num in range(start, finish + 1):
        # check if meets any fizz condition AND any buzz condition
        meets_fizz = (num % 3 == 0 or '3' in str(num))
        meets_buzz = (num % 5 == 0 or '5' in str(num))
        
        if meets_fizz and meets_buzz:
            print('fizzbuzz')
        elif meets_fizz:
            print('fizz')
        elif meets_buzz:
            print('buzz')
        else:
            print(num)