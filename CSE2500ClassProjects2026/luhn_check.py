def luhn_check(card_number):
    digits = [int(d) for d in str(card_number)]
    digits.reverse()
    
    total = 0
    for i, digit in enumerate(digits):
        if i % 2 == 1:        # every second digit from the right
            digit *= 2
            if digit > 9:
                digit -= 9    # mod 9 property we talked about!
        total += digit
    
    return total % 10 == 0    # valid if sum mod 10 equals 0

# Test it
print(luhn_check(4532015112830366))  # True — valid card number
print(luhn_check(1234567890123456))  # False — invalid card number