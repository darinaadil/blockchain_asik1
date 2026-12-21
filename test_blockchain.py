# Contains machine-generated lines (AI). Learning project only.
import unittest # [AI]
from sha256_generated import sha256_borrowed # [AI]
from merkle_generated import merkle_root_synthetic, merkle_proof_synthetic, verify_proof_synthetic # [AI]

class TestBlockchain_artificial(unittest.TestCase): # [AI]
    def test_sha256_artificial(self): # [AI]
        self.assertEqual(sha256_borrowed(""), "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855") # [AI]
        self.assertEqual(sha256_borrowed("abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") # [AI]
    def test_merkle_artificial(self): # [AI]
        self.assertEqual(merkle_root_synthetic(["a", "b"]), "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da") # [AI]
        self.assertEqual(merkle_root_synthetic(["a", "b", "c"]), "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38") # [AI]
        root = merkle_root_synthetic(["a", "b", "c"]) # [AI]
        proof = merkle_proof_synthetic(["a", "b", "c"], 1) # [AI]
        self.assertTrue(verify_proof_synthetic("b", proof, root)) # [AI]

if __name__ == "__main__": # [AI]
    unittest.main() # [AI]
