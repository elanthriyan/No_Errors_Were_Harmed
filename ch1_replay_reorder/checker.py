"""
Flag checker for Challenge 1: Replay Reorder.

Usage:
    python3 checker.py <your_computed_correct_balance>

This does NOT contain the flag. It hashes your answer the same way the
flag was derived and tells you if you got it right. If correct, it
prints the actual flag to submit.
"""
import sys, hashlib

SALT = "ch1_r3pl4y_s4lt_8f2a"

with open(__file__.rsplit("/", 1)[0] + "/.target_hash") as f:
    TARGET_HASH = f.read().strip()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 checker.py <correct_final_balance>")
        sys.exit(1)
    try:
        balance = int(sys.argv[1])
    except ValueError:
        print("Balance must be an integer.")
        sys.exit(1)

    flag_raw = f"FLAG_CTF_{balance}_{SALT}"
    flag = "FLAG{" + hashlib.sha256(flag_raw.encode()).hexdigest()[:32] + "}"
    candidate_hash = hashlib.sha256(flag.encode()).hexdigest()

    if candidate_hash == TARGET_HASH:
        print("Correct! Your flag is:")
        print(flag)
    else:
        print("Incorrect balance. Keep digging into the replay logic.")

if __name__ == "__main__":
    main()
