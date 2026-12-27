import unittest
from mem_witness.core import build_tree, generate_proof, verify_proof

class TestMemWitness(unittest.TestCase):
    def test_proof_roundtrip_odd_and_even(self):
        for n in (1, 2, 3, 5, 8, 13):
            items = [f"event-{i}".encode() for i in range(n)]
            root, _ = build_tree(items)
            for idx in range(n):
                p = generate_proof(items, idx)
                self.assertEqual(p["root"], root)
                self.assertTrue(verify_proof(items[idx], root, p["proof"]))
                self.assertFalse(verify_proof(items[idx] + b"!", root, p["proof"]))
