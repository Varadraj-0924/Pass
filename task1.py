import re

def check_pass_strength(password):
    if len(password) < 8:
        return "Weak pass(Too short)"

    if not re.search("[A-Z]", password):
        return "Weak pass (No uppercase letter)"

    if not re.search("[a-z]", password):
        return "Weak pass (No lowercase letter)"

    if not re.search("[0-9]", password):
        return "Weak pass (No digit)"

    if not re.search("[@#$%^&*!]", password):
        return "normal pass  (Add special character)"

    return "Strong passward"


pwd = input("Enter password: ")
print(check_pass_strength(pwd))
