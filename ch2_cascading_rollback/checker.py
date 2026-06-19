"""
Flag checker for Challenge 2: Cascading Rollback.

Usage:
    python3 checker.py <your_computed_correct_checksum>
"""
import sys, hashlib

SALT = "ch2_r0llb4ck_s4lt_c91d"

with open(__file__.rsplit("/", 1)[0] + "/.target_hash") as f:
    TARGET_HASH = f.read().strip()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 checker.py <correct_checksum>")
        sys.exit(1)
    try:
        checksum = int(sys.argv[1])
    except ValueError:
        print("Checksum must be an integer.")
        sys.exit(1)

    flag_raw = f"FLAG_CTF_{checksum}_{SALT}"
    flag = "FLAG{" + hashlib.sha256(flag_raw.encode()).hexdigest()[:32] + "}"
    candidate_hash = hashlib.sha256(flag.encode()).hexdigest()

    if candidate_hash == TARGET_HASH:
        print("Correct! Your flag is:")
        print(flag)
    else:
        print("Incorrect checksum. Re-examine which transfers depended on the failed one.")

if __name__ == "__main__":
    main()
