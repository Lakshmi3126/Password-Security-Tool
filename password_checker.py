import random
import string
import math


# PASSWORD GENERATOR

def generate_password(length=12):

    if length < 4:
        return "Password length should be at least 4."

    all_char = (
        string.ascii_uppercase
        + string.ascii_lowercase
        + string.digits
        + string.punctuation
    )

    password_chars = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    for i in range(length - 4):
        password_chars.append(random.choice(all_char))

    random.shuffle(password_chars)

    password = ''.join(password_chars)

    return password


# PASSWORD CHECKER

def check_password(password):

    if len(password) < 8:

        return {
            "error": "Password should be at least 8 characters long."
        }

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    special_chars = "!@#$%^&*()-+=_[]{}|;:'\",.<>?/"

    for char in password:

        if char.isupper():
            has_upper = True

        if char.islower():
            has_lower = True

        if char.isdigit():
            has_digit = True

        if char in special_chars:
            has_special = True


    # SUGGESTIONS 

    suggestions = []

    if not has_upper:
        suggestions.append("Add uppercase letter")

    if not has_lower:
        suggestions.append("Add lowercase letter")

    if not has_digit:
        suggestions.append("Add digit")

    if not has_special:
        suggestions.append("Add special character")


    # ENTROPY 

    pool_size = 0

    if has_upper:
        pool_size += 26

    if has_lower:
        pool_size += 26

    if has_digit:
        pool_size += 10

    if has_special:
        pool_size += len(special_chars)

    entropy = math.log2(pool_size ** len(password))


    # STRENGTH 

    if entropy <= 28:
        strength = "Very Weak"

    elif entropy <= 35:
        strength = "Weak"

    elif entropy <= 59:
        strength = "Medium"

    elif entropy <= 127:
        strength = "Strong"

    else:
        strength = "Very Strong"


    # TIME TO CRACK 

    guesses_per_second = 1000000000

    combinations = pool_size ** len(password)

    time_to_crack_seconds = combinations / guesses_per_second

    if time_to_crack_seconds < 60:

        crack_time = f"{time_to_crack_seconds:.2f} seconds"

    elif time_to_crack_seconds < 3600:

        crack_time = f"{time_to_crack_seconds / 60:.2f} minutes"

    elif time_to_crack_seconds < 31536000:

        crack_time = f"{time_to_crack_seconds / 3600:.2f} hours"

    elif time_to_crack_seconds < 3153600000:

        crack_time = f"{time_to_crack_seconds / 31536000:.2f} years"

    else:
        crack_time = "Practically uncrackable"


    # ---------------- RETURN RESULT ---------------- #

    return {

        "strength": strength,

        "entropy": round(entropy, 2),

        "crack_time": crack_time,

        "suggestions": suggestions
    }