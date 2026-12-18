"""One-line excuse for being late to work, for the make.fun bounty.

The whole entry is a single sentence. The joke is built on a small
act of self-sabotage: arriving early, celebrating that rare victory
with a nap, and being woken by the one person the excuse is for.
"""

# The excuse itself. Kept on one line and well under the 160-character
# cap so it lands in a single read, with no setup wasted.
EXCUSE = (
    "I arrived 20 minutes early, took a victory nap in my car, "
    "and woke up to my boss knocking on the window."
)


import os


def output_path():
    """Where entry.txt belongs: the grader's dir if given, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
