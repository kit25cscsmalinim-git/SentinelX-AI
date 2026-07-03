import math
import string


def analyze_password(password):
    score = 0
    suggestions = []

    length = len(password)

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    # Length
    if length >= 8:
        score += 20
    else:
        suggestions.append("Use at least 8 characters.")

    if length >= 12:
        score += 15

    # Character Types
    if has_upper:
        score += 15
    else:
        suggestions.append("Add uppercase letters.")

    if has_lower:
        score += 15
    else:
        suggestions.append("Add lowercase letters.")

    if has_digit:
        score += 15
    else:
        suggestions.append("Add numbers.")

    if has_symbol:
        score += 20
    else:
        suggestions.append("Add special characters.")

    score = min(score, 100)

    # Strength
    if score >= 90:
        strength = "Very Strong"

    elif score >= 70:
        strength = "Strong"

    elif score >= 50:
        strength = "Medium"

    elif score >= 30:
        strength = "Weak"

    else:
        strength = "Very Weak"

    # Entropy
    charset = 0

    if has_lower:
        charset += 26

    if has_upper:
        charset += 26

    if has_digit:
        charset += 10

    if has_symbol:
        charset += 32

    entropy = 0

    if charset:
        entropy = round(length * math.log2(charset), 2)

    # Crack Time Estimate
    if entropy > 100:
        crack = "Millions of years"

    elif entropy > 80:
        crack = "Thousands of years"

    elif entropy > 60:
        crack = "Years"

    elif entropy > 40:
        crack = "Months"

    elif entropy > 30:
        crack = "Days"

    else:
        crack = "Instantly"

    return {
        "password": password,
        "score": score,
        "strength": strength,
        "entropy": entropy,
        "crack_time": crack,
        "suggestions": suggestions
    }