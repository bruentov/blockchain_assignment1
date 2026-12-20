import os
import unittest
from hash_lib import sha256, avalanche_diff
from merkle import merkle_root, merkle_proof, verify_merkle_proof
from blockchain import gen_mine_block, check_chain, load_chain, save_chain

class TestBlockchain(unittest.TestCase):
    def test_sha256_vectors(self):
        self.assertEqual(
            sha256(""),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        )
        self.assertEqual(
            sha256("abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        )

    def test_avalanche(self):
        diff = avalanche_diff("abc", "abd")
        self.assertGreater(diff, 0)

    def test_merkle_vectors(self):
        self.assertEqual(
            merkle_root(["a", "b"]),
            "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da"
        )
        self.assertEqual(
            merkle_root(["a", "b", "c"]),
            "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38"
        )

    def test_merkle_proof(self):
        recs = ["a", "b", "c"]
        root = merkle_root(recs)
        proof = merkle_proof(recs, 1)
        self.assertTrue(verify_merkle_proof("b", proof, root))
        self.assertFalse(verify_merkle_proof("x", proof, root))

    def test_mine_and_verify(self):
        test_file = "test_chain.json"
        if os.path.exists(test_file):
            os.remove(test_file)
        data = load_chain(test_file)
        data["pending"].append("Alice -> Bob: 30")
        save_chain(test_file, data)
        b = gen_mine_block(test_file, "Miner1")
        self.assertTrue(b["hash"].startswith("00"))
        ok, _ = check_chain(test_file)
        self.assertTrue(ok)
        os.remove(test_file)

if __name__ == "__main__":
    unittest.main()