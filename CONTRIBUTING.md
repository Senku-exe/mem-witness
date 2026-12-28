# Contributing to `mem-witness`

Content-addressed SHA-256 Merkle tree, O(log N) inclusion proof generator, and tamper-evident audit bundle verifier.

This project follows the [Senku.exe Contributing Guidelines](https://github.com/Senku-exe/.github/blob/main/CONTRIBUTING.md).

## Local Setup & Verification

```bash
git clone https://github.com/Senku-exe/mem-witness.git
cd mem-witness
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Standards

- Keep runtime dependencies at zero (`dependencies = []`).
- Preserve deterministic outputs and clear CLI exit codes.
- Add unit tests for every bug fix or feature.
- Never commit secrets, tokens, or `.env` values.
