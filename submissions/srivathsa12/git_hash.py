"""Task 2: How Git Names Your Files.

Copy this file to submissions/<your-username>/git_hash.py and fill in the two
functions. Read tasks/02-how-git-names-files.md before you start.

Try it:    python3 submissions/<your-username>/git_hash.py hello.txt
Compare:   git hash-object hello.txt
Test it:   python3 tools/check.py <your-username>
"""
import hashlib  # noqa: F401  (you will need it)
import sys


def blob_hash(content: bytes) -> str:
    """Return the 40-character id that Git gives a file holding these bytes.

    It must print the same thing as `git hash-object <file>`.
    """
    length = len(content)
    header = f"blob {length}\0".encode()
    result = hashlib.sha1(header + content).hexdigest()
    return result
    


def tree_hash(files: dict) -> str:
    """Return the id that Git gives a folder holding these files."""

    entries = b""

    for name in sorted(files):
        content = files[name]

        mode = b"100644 "
        filename = name.encode()
        separator = b"\0"

        file_hash = bytes.fromhex(blob_hash(content))

        entries += mode + filename + separator + file_hash

    header = f"tree {len(entries)}\0".encode()

    return hashlib.sha1(header + entries).hexdigest()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 git_hash.py FILE [FILE ...]")
    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            print(blob_hash(f.read()), path)
