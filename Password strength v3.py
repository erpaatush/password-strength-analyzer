import re
import math

# --- Color Output ---
RED = "\033[91m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RESET = "\033[0m"

def calculate_entropy(password):
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32
    
    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)

def detect_patterns(password):
    patterns = []

    # Repeating characters
    if re.search(r"(.)\1{2,}", password):
        patterns.append("Avoid repeating characters like aaa or 111.")

    # Sequential characters
    if "abc" in password.lower() or "123" in password:
        patterns.append("Avoid simple sequences like abc or 123.")

    return patterns

def check_password_strength(password):
    score = 0
    feedback = []

    # Length
    if len(password) >= 14:
        score += 3
    elif len(password) >= 10:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Increase length to at least 8–12 characters.")

    # Upper/lower
    if re.search(r"[A-Z]", password): score += 1
    else: feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password): score += 1
    else: feedback.append("Add lowercase letters.")

    # Numbers
    if re.search(r"[0-9]", password): score += 1
    else: feedback.append("Add numbers.")

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): score += 2
    else: feedback.append("Add special characters.")

    # Common password warning
    common = ["password", "123456", "admin", "qwerty"]
    if password.lower() in common:
        feedback.append("This is a commonly used password. Avoid it.")

    # Pattern detection
    feedback.extend(detect_patterns(password))

    # Complexity score
    entropy = calculate_entropy(password)

    # Strength categories (based on entropy)
    if entropy < 28:
        strength = RED + "VERY WEAK" + RESET
    elif entropy < 36:
        strength = YELLOW + "WEAK" + RESET
    elif entropy < 60:
        strength = YELLOW + "MEDIUM" + RESET
    else:
        strength = GREEN + "STRONG" + RESET

    return strength, entropy, feedback


# --- Program Execution ---
password = input("Enter password to analyze: ")

strength, entropy, suggestions = check_password_strength(password)

print("\nPassword Strength:", strength)
print("Password Complexity Score (Entropy):", entropy, "bits")

if suggestions:
    print("\nSuggestions to improve:")
    for s in suggestions:
        print("-", s)
else:
    print(GREEN + "Your password looks secure!" + RESET)

