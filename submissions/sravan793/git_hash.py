"""Task 2: How Git Names Your Files."""
import hashlib
import sys


def blob_hash(content: bytes) -> str:
    """Return the 40-character id that Git gives a file holding these bytes."""
    header = b"blob " + str(len(content)).encode() + b"\0"
    return hashlib.sha1(header + content).hexdigest()


def tree_hash(files: dict) -> str:
    """Return the id that Git gives a folder holding these files."""
    body = b""
    for name in sorted(files):
        entry = (
            b"100644 "
            + name.encode()
            + b"\0"
            + bytes.fromhex(blob_hash(files[name]))
        )
        body += entry
    header = b"tree " + str(len(body)).encode() + b"\0"
    return hashlib.sha1(header + body).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 git_hash.py FILE [FILE ...]")
    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            print(blob_hash(f.read()), path)
