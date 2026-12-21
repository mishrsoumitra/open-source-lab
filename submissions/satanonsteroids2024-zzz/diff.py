"""Find a minimal sequence of line additions and deletions."""
import sys


def diff(old: list, new: list) -> list:
    rows, cols = len(old), len(new)
    lengths = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows - 1, -1, -1):
        for j in range(cols - 1, -1, -1):
            if old[i] == new[j]:
                lengths[i][j] = 1 + lengths[i + 1][j + 1]
            else:
                lengths[i][j] = max(lengths[i + 1][j], lengths[i][j + 1])

    result = []
    i = j = 0
    while i < rows and j < cols:
        if old[i] == new[j]:
            result.append(("=", old[i]))
            i += 1
            j += 1
        elif lengths[i + 1][j] >= lengths[i][j + 1]:
            result.append(("-", old[i]))
            i += 1
        else:
            result.append(("+", new[j]))
            j += 1
    result.extend(("-", line) for line in old[i:])
    result.extend(("+", line) for line in new[j:])
    return result


def to_patch(script: list) -> str:
    signs = {"=": " ", "-": "-", "+": "+"}
    return "\n".join(signs[op] + line for op, line in script)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: python3 diff.py OLD_FILE NEW_FILE")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as file:
        old_lines = file.read().splitlines()
    with open(sys.argv[2], encoding="utf-8") as file:
        new_lines = file.read().splitlines()
    print(to_patch(diff(old_lines, new_lines)))
