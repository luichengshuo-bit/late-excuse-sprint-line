"""make.fun entry: The Funniest One-Line Late Excuse sprint."""

import os

SENTENCE = "I had to walk all the way back inside to lock a front door that wasn't even there."

def main():
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        file_path = os.path.join(target_dir, "entry.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (OSError, PermissionError):
        file_path = "entry.txt"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
