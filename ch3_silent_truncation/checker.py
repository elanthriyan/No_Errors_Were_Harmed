"""
Flag checker for Challenge 3: Silent Truncation.

Usage:
    python3 checker.py <your_computed_correct_total_cents>
"""
import sys, hashlib

SALT = "ch3_trunc4t10n_s4lt_77be"

with open(__file__.rsplit("/", 1)[0] + "/.target_hash") as f:
    TARGET_HASH = f.read().strip()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 checker.py <correct_total_cents>")
        sys.exit(1)
    try:
        total = int(sys.argv[1])
    except ValueError:
        print("Total must be an integer (cents).")
        sys.exit(1)

    flag_raw = f"FLAG_CTF_{total}_{SALT}"
    flag = "FLAG{" + hashlib.sha256(flag_raw.encode()).hexdigest()[:32] + "}"
    candidate_hash = hashlib.sha256(flag.encode()).hexdigest()

    if candidate_hash == TARGET_HASH:
        print("Correct! Your flag is:")
        print(flag)
    else:
        print("Incorrect total. Think about WHEN rounding should happen.")

if __name__ == "__main__":
    main()
