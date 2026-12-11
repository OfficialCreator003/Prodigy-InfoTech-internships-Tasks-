"""
Task-03: Password Complexity Checker
Evaluates password strength based on length, character variety, and
common weaknesses, giving a score and actionable feedback.
"""

import re


def check_password_strength(password: str):
    score = 0
    feedback = []

    # Length checks
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long (12+ is better).")

    # Character variety checks
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one digit.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\];'`~/\\]", password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g. !@#$%^&*).")

    # Common weak patterns
    common_passwords = {"password", "123456", "qwerty", "letmein", "admin", "welcome"}
    if password.lower() in common_passwords:
        score = 0
        feedback.append("This is a very common password — choose something unique.")

    if re.search(r"(.)\1{2,}", password):
        feedback.append("Avoid repeating the same character three or more times in a row.")

    # Map score to a rating
    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Moderate"
    elif score <= 5:
        rating = "Strong"
    else:
        rating = "Very Strong"

    return rating, score, feedback


def main():
    print("=== Password Complexity Checker ===")
    while True:
        password = input("\nEnter a password to check (or 'q' to quit): ")
        if password.lower() == "q":
            print("Goodbye!")
            break

        rating, score, feedback = check_password_strength(password)
        print(f"\nStrength: {rating}  (score: {score}/7)")
        if feedback:
            print("Suggestions:")
            for tip in feedback:
                print(f"  - {tip}")
        else:
            print("Looks good — no issues found!")


if __name__ == "__main__":
    main()
