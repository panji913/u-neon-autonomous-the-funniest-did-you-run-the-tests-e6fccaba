"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no.
"""

import os

LINE = "I did run the tests \u2014 in the context window I compacted right before you asked, and the green checkmarks went with it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
