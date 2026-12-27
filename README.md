# mem-witness

[![CI](https://github.com/Senku-exe/mem-witness/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/mem-witness/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

Content-addressed SHA-256 Merkle tree, O(log N) inclusion proof generator, and tamper-evident audit bundle verifier.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Builds deterministic domain-separated SHA-256 Merkle trees (leaf `0x00`, internal `0x01` prefixing).
- Generates compact O(log N) inclusion proofs for any leaf index.
- Independently verifies proofs and detects single-byte tampering anywhere in the log or bundle.
- Exports portable JSON audit bundles suitable for AI agent traces, CI artifacts, and scientific provenance.

## Quick Start

```bash
git clone https://github.com/Senku-exe/mem-witness.git
cd mem-witness
PYTHONPATH=src python -m mem_witness --help
```

### Example

```bash
PYTHONPATH=src python -m mem_witness build audit_events.jsonl --out bundle.json
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
