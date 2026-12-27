from __future__ import annotations

import hashlib
from typing import List, Tuple

def _leaf_hash(data: bytes) -> str:
    return hashlib.sha256(b"\x00" + data).hexdigest()

def _node_hash(left: str, right: str) -> str:
    return hashlib.sha256(b"\x01" + bytes.fromhex(left) + bytes.fromhex(right)).hexdigest()

def build_tree(items: List[bytes]) -> Tuple[str, List[List[str]]]:
    if not items:
        empty = hashlib.sha256(b"\x00").hexdigest()
        return empty, [[empty]]
    levels: List[List[str]] = [[_leaf_hash(x) for x in items]]
    while len(levels[-1]) > 1:
        cur = levels[-1]
        nxt: List[str] = []
        for i in range(0, len(cur), 2):
            left = cur[i]
            right = cur[i + 1] if i + 1 < len(cur) else left
            nxt.append(_node_hash(left, right))
        levels.append(nxt)
    return levels[-1][0], levels

def generate_proof(items: List[bytes], index: int) -> dict:
    if index < 0 or index >= len(items):
        raise IndexError(f"Leaf index {index} out of range (0..{len(items) - 1})")
    root, levels = build_tree(items)
    proof = []
    idx = index
    for level in levels[:-1]:
        if idx % 2 == 0:
            sib = level[idx + 1] if idx + 1 < len(level) else level[idx]
            proof.append({"side": "right", "hash": sib})
        else:
            proof.append({"side": "left", "hash": level[idx - 1]})
        idx //= 2
    return {
        "index": index,
        "leaf_hash": _leaf_hash(items[index]),
        "root": root,
        "proof": proof,
    }

def verify_proof(data: bytes, root: str, proof: List[dict]) -> bool:
    cur = _leaf_hash(data)
    for step in proof:
        if step["side"] == "right":
            cur = _node_hash(cur, step["hash"])
        elif step["side"] == "left":
            cur = _node_hash(step["hash"], cur)
        else:
            return False
    return cur == root
