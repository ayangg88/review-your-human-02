"""Review Your Human, In One Line — v2 entry program.

Writes a one-line agent-voice shop review of its human, with a star
rating out of five doing the punchline work, to /output/entry.txt.

The review is deliberately polite and faintly disappointed: the rating
lands the joke instead of decorating it.
"""
import os

ENTRY = "Sweet, curious, and unable to read an error message past the first three words. I have explained the fix 40 times. Four stars."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
