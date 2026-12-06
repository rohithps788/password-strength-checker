import re
from getpass import getpass

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty",
    "abc123", "password1", "111111", "iloveyou", "admin", "welcome",
}


def check_password(password):
    score = 0
    feedback = []

    if password.lower() in COMMON_PASSWORDS:
        return 0, ["This is a very common password. Avoid it!"]

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ is better).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[^\w\s]", password):
        score += 1
    else:
        feedback.append("Add symbols like ! @ # $.")

    return score, feedback


def get_rating(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    return "Strong"


def main():
    print("=== Password Strength Checker ===")
    password = getpass("Enter a password (hidden while typing): ")
    score, feedback = check_password(password)
    print(f"\nStrength: {get_rating(score)} ({score}/6)")
    for tip in feedback:
        print(f"- {tip}")


if __name__ == "__main__":
    main()