"""Compute Git-compatible object IDs for blobs and flat trees."""
import hashlib
import sys


def blob_hash(content: bytes) -> str:
    header = f"blob {len(content)}\0".encode("ascii")
    return hashlib.sha1(header + content).hexdigest()


def tree_hash(files: dict) -> str:
    entries = []
    for name in sorted(files, key=lambda item: item.encode("utf-8")):
        encoded_name = name.encode("utf-8")
        object_id = bytes.fromhex(blob_hash(files[name]))
        entries.append(b"100644 " + encoded_name + b"\0" + object_id)
    content = b"".join(entries)
    return hashlib.sha1(f"tree {len(content)}\0".encode("ascii") + content).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 git_hash.py FILE [FILE ...]")
    for path in sys.argv[1:]:
        with open(path, "rb") as file:
            print(blob_hash(file.read()), path)
