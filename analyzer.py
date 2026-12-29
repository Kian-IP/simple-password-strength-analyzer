"""Simple, personal-information-aware password strength analyzer."""
import math
import string
from getpass import getpass

COMMON = {"password", "123456", "123456789", "12345678", "qwerty", "abc123",
          "111111", "iloveyou", "admin", "welcome", "letmein", "monkey", "dragon"}
SUBSTITUTIONS = str.maketrans("@4301!$5", "aaeoiiss")
LEVELS = ["Very weak", "Weak", "Medium", "Strong", "Very strong"]


def estimate_bits(password):
    """Rough upper bound: assumes every character was chosen at random."""
    pools = [string.ascii_lowercase, string.ascii_uppercase,
             string.digits, string.punctuation + " "]
    size = sum(len(p) for p in pools if any(c in p for c in password))
    if any(not any(c in p for p in pools) for c in password):
        size += 30  # letters or symbols outside English ASCII
    return len(password) * math.log2(size) if size else 0


def analyze(password, personal_info=()):
    """Return (score from 0 to 4, list of advice)."""
    bits = estimate_bits(password)
    score = sum(bits >= limit for limit in (28, 40, 60, 80))
    advice = []
    lower = password.lower()
    variants = (lower, lower.translate(SUBSTITUTIONS))

    if len(password) < 12:
        score = min(score, 2)
        advice.append("Use at least 12 characters (a long passphrase is even better).")
    base = lower.rstrip(string.digits + string.punctuation)
    if any(v in COMMON for v in (*variants, base, base.translate(SUBSTITUTIONS))):
        score = 0
        advice.append("This is based on a very common password.")
    for item in personal_info:
        item = item.strip().lower()
        if len(item) >= 3 and any(item in v for v in variants):
            score = min(score, 1)
            advice.append(f"Remove personal information: '{item}'.")
    if len(password) >= 8 and len(set(password)) < 5:
        score = min(score, 2)
        advice.append("Too many repeated characters.")
    if any(seq in lower for seq in ("1234", "abcd", "qwer", "asdf")):
        score = min(score, 2)
        advice.append("Avoid sequences and keyboard patterns.")
    return score, advice


def main():
    print("Password Strength Analyzer (nothing is saved or sent)\n")
    info = input("Your name, birth year, pet, etc. (comma separated, optional): ")
    password = getpass("Password to check (input is hidden): ")
    if not password:
        print("No password entered.")
        return
    score, advice = analyze(password, info.split(","))
    print(f"\nStrength: {LEVELS[score]} ({score}/4)")
    for line in advice:
        print(f" - {line}")


if __name__ == "__main__":
    main()
