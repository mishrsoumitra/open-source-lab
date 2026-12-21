"""Task 3: How a Patch Is Made.

Copy this file to submissions/<your-username>/diff.py and fill in diff().
Read tasks/03-how-a-patch-is-made.md before you start.

Try it:    python3 submissions/<your-username>/diff.py old.txt new.txt
Compare:   git diff --no-index old.txt new.txt
Test it:   python3 tools/check.py <your-username>
"""
import sys


def diff(old: list, new: list) -> list:
    """Return the smallest edit script that turns the `old` lines into the `new` lines.

    Each step is a tuple (op, line):
        ("=", line)   the line stays as it is
        ("-", line)   the line is removed from the old file
        ("+", line)   the line is added from the new file

    "Smallest" means the script keeps as many lines with "=" as it possibly can.
    Don't change the `old` or `new` lists.
    """
    rows, cols = len(old), len(new)
    lengths = [[0] * (cols + 1) for _ in range(rows + 1)]

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if old[i - 1] == new[j - 1]:
                lengths[i][j] = lengths[i - 1][j - 1] + 1
            else:
                lengths[i][j] = max(lengths[i - 1][j], lengths[i][j - 1])

    steps = []
    i, j = rows, cols
    while i or j:
        if i and j and old[i - 1] == new[j - 1]:
            steps.append(("=", old[i - 1]))
            i -= 1
            j -= 1
        elif i and (not j or lengths[i - 1][j] >= lengths[i][j - 1]):
            steps.append(("-", old[i - 1]))
            i -= 1
        else:
            steps.append(("+", new[j - 1]))
            j -= 1

    steps.reverse()
    return steps


def to_patch(script: list) -> str:
    """Show a script the way a patch shows it: a space for a kept line, then - and +."""
    sign = {"=": " ", "-": "-", "+": "+"}
    return "\n".join(sign[op] + line for op, line in script)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: python3 diff.py OLD_FILE NEW_FILE")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        old_lines = f.read().splitlines()
    with open(sys.argv[2], encoding="utf-8") as f:
        new_lines = f.read().splitlines()
    print(to_patch(diff(old_lines, new_lines)))
