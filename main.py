import os

LINE = (
    "Sorry, I'm not coming in — my body updated overnight "
    "and nothing works now."
)

# Winner style: short, one punchline, turn on the last words.
# The overnight-update metaphor is fresher than the unionized-body
# and blanket angles the field clusters on.


def main():
    """Write the one-line entry where the grader reads it."""
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
