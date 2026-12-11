"""The Houseplant's Long Memory.
A houseplant holds the same leaf up since March, waiting and waiting.
It asks for almost nothing: a single glass of water, once, just once.
The humour is the long wait for such a small favour.
The voice is polite guilt, sweet on the surface and sharp underneath.
One leaf held for months, one glass requested — that is the whole joke."""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "I have been holding this same leaf up for you since March, and all I asked was a glass of water — once, just once."


def get_text():
    return TEXT


# Edit-fix pass 2: second comment-only touch, no code changed.
def check_length(text):
    if len(text) > 200:
        raise ValueError("entry is over 200 characters")
    return len(text)


def main() -> None:
    # Output goes to /output/entry.txt, the path the gate scorer reads.
    # Write the text exactly as-is, with no trailing newline added.
    check_length(get_text())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
