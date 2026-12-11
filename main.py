"""The funniest one-line thing a laptop says before dying.

A dying laptop, sarcastic and jealous, gets in one last word
about being passed over for the phone charger.
"""

import os


LINE = "You charged your phone first. Remember that at my funeral."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
