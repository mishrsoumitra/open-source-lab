import hashlib

def blob_hash(content: bytes) -> str:
    return hashlib.sha1(f'blob {len(content)}\0'.encode('utf-8')+content).hexdigest()


def tree_hash(files: dict[str, bytes]) -> str:
    blobs: dict[str, bytes] = {}
    subtrees: dict[str, dict[str, bytes]] = {}

    for path, content in files.items():
        if '/' in path:
            dirname, rest = path.split('/', 1)
            subtrees.setdefault(dirname, {})[rest] = content
        else:
            blobs[path] = content

    entries = []
    for name, content in blobs.items():
        raw_sha = bytes.fromhex(blob_hash(content))
        entries.append((name, "100644", name, raw_sha))

    for dirname, subfiles in subtrees.items():
        raw_sha = bytes.fromhex(tree_hash(subfiles))
        # Git sorts directories as if they end with a trailing '/'
        entries.append((dirname + '/', '40000', dirname, raw_sha))

    # Git's sorting rule
    entries.sort(key=lambda e:e[0])

    body = b"".join(
        f"{mode} {name}\0".encode('utf-8') + raw_sha
        for _, mode, name, raw_sha in entries
    )
    header = f"tree {len(body)}\0".encode('utf-8')

    return hashlib.sha1(header + body).hexdigest()

