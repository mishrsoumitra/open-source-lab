import hashlib
import sys


def blob_hash(content: bytes) -> str:
    header = b"blob " + str(len(content)).encode() + b"\0"
    return hashlib.sha1(header + content).hexdigest()


def tree_hash(files: dict) -> str:
    entries = []

    for filename, content in files.items():
        name = filename.encode("utf-8")
        blob_id = bytes.fromhex(blob_hash(content))
        entry = b"100644 " + name + b"\0" + blob_id
        entries.append((name, entry))

    entries.sort(key=lambda item: item[0])
    tree_content = b"".join(entry for _, entry in entries)
    header = b"tree " + str(len(tree_content)).encode() + b"\0"
    return hashlib.sha1(header + tree_content).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 git_hash.py FILE [FILE ...]")
        sys.exit(1)

    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            print(blob_hash(f.read()), path)
