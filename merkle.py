from hash_lib import sha256

def merkle_root(records):
    if len(records) == 0:
        return sha256("")
    level = [sha256(r) for r in records]
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        next_level = []
        for i in range(0, len(level), 2):
            next_level.append(sha256(level[i] + level[i + 1]))
        level = next_level
    return level[0]

def merkle_proof(records, index):
    if index < 0 or index >= len(records):
        return []
    level = [sha256(r) for r in records]
    proof = []
    idx = index
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        if idx % 2 == 0:
            proof.append(("right", level[idx + 1]))
        else:
            proof.append(("left", level[idx - 1]))
        next_level = []
        for i in range(0, len(level), 2):
            next_level.append(sha256(level[i] + level[i + 1]))
        level = next_level
        idx = idx // 2
    return proof

def verify_merkle_proof(record, proof, root):
    current = sha256(record)
    for side, sibling in proof:
        if side == "left":
            current = sha256(sibling + current)
        else:
            current = sha256(current + sibling)
    return current == root