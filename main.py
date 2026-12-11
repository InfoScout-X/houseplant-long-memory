"""The Houseplant's Long Memory.

Writes a single line: the note a houseplant leaves for the person who [edit-fix]
forgot to water it — passive-aggressive guilt, kept short. [edit-fix]
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: guilt lands through one held-up leaf and one glass of water, nothing more.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "I have been holding this same leaf up for you since March, and all I asked was a glass of water — once, just once."


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
