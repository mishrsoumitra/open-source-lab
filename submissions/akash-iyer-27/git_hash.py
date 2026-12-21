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
    header = f"blob {len(content)}\0".encode("utf-8")
    return hashlib.sha1(header + content).hexdigest()


def tree_hash(files: dict) -> str:
    entries = []

    for name in sorted(files, key=lambda name: name.encode("utf-8")):
        entry = (
            b"100644 "
            + name.encode("utf-8")
            + b"\0"
            + bytes.fromhex(blob_hash(files[name]))
        )
        entries.append(entry)

    content = b"".join(entries)
    header = f"tree {len(content)}\0".encode("utf-8")
    return hashlib.sha1(header + content).hexdigest()

    content = b"".join(entries)
    header = f"tree {len(content)}\0".encode("utf-8")
    return hashlib.sha1(header + content).hexdigest()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 git_hash.py FILE [FILE ...]")
    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            print(blob_hash(f.read()), path)
