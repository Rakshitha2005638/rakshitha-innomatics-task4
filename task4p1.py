def validate_recharge(amount):
    valid_plans = [199, 299, 399, 599]
    
    if amount < 50:
        print("Recharge amount must be at least ₹50")
        return False
    elif amount not in valid_plans:
        print("Invalid Plan! Available plans:", valid_plans)
        return False
    else:
        print("Recharge Successful ✅")
        return True


# Retry using while loop
while True:
    try:
        amt = int(input("Enter recharge amount: "))
        if validate_recharge(amt):
            break
    except ValueError:
        print("Please enter a valid number.")
