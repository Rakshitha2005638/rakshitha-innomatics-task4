def check_password_strength(password):
    special_chars = "@#$"
    has_digit = False
    has_special = False
    
    if len(password) < 8:
        return "Password too short ❌"
    
    for char in password:
        if char.isdigit():
            has_digit = True
        if char in special_chars:
            has_special = True
    
    if has_digit and has_special:
        return "Strong Password ✅"
    else:
        return "Weak Password ❌"


pwd = input("Enter password: ")
print(check_password_strength(pwd))
