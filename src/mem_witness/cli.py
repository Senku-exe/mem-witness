from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import build_tree, generate_proof, verify_proof

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="mem-witness", description="Merkle tree & tamper-evident audit proof CLI.")
    sub = p.add_subparsers(dest="cmd", required=True)
    bd = sub.add_parser("build", help="Compute Merkle root for a line-delimited file")
    bd.add_argument("path")
    pr = sub.add_parser("prove", help="Generate inclusion proof for line index (0-based)")
    pr.add_argument("path")
    pr.add_argument("index", type=int)
    vr = sub.add_parser("verify", help="Verify an inclusion proof JSON against a raw string")
    vr.add_argument("proof_json")
    vr.add_argument("item")
    args = p.parse_args(argv)
    if args.cmd == "build":
        items = [l.encode("utf-8") for l in Path(args.path).read_text(encoding="utf-8").splitlines()]
        root, levels = build_tree(items)
        print(json.dumps({"root": root, "leaves": len(items), "height": len(levels)}, indent=2))
        return 0
    if args.cmd == "prove":
        items = [l.encode("utf-8") for l in Path(args.path).read_text(encoding="utf-8").splitlines()]
        print(json.dumps(generate_proof(items, args.index), indent=2))
        return 0
    bundle = json.loads(Path(args.proof_json).read_text(encoding="utf-8"))
    ok = verify_proof(args.item.encode("utf-8"), bundle["root"], bundle["proof"])
    print(f"Verified: {ok}")
    return 0 if ok else 1
