import re

def pass_checker(pwd):
    strength = 0
    feedback = []

    # Length check
    if len(pwd) >= 8:
        strength += 1
    else:
        feedback.append(" Password should be at least 8 characters long!")

    # Uppercase check
    if re.search(r"[A-Z]", pwd):
        strength += 1
    else:
        feedback.append(" Add at least one uppercase letter!")

    # Lowercase check
    if re.search(r"[a-z]", pwd):
        strength += 1
    else:
        feedback.append(" Add at least one lowercase letter!")

    # Digit check
    if re.search(r"\d", pwd):
        strength += 1
    else:
        feedback.append(" Include at least one number!")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", pwd):
        strength += 1
    else:
        feedback.append("Use at least one special character! (!@#$...).")

    # Strength classification
    if strength == 5:
        return "Strong Password"
    elif 3 <= strength < 5:
        return "Medium Password\n" + "\n".join(feedback)
    else:
        return "Weak Password\n" + "\n".join(feedback)

# sample input
pwd = input("Enter your password: ")
print(pass_checker(pwd))
