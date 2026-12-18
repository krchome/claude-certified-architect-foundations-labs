import unittest
from exercise.normalize import normalize

class NormalizeTests(unittest.TestCase):
    def test_alias(self): self.assertEqual(normalize("on truck"),"IN_TRANSIT")
    def test_pending(self): self.assertEqual(normalize(" awaiting dispatch "),"PENDING")
    def test_case(self): self.assertEqual(normalize("Delivered"),"DELIVERED")
    def test_null(self): self.assertEqual(normalize(None),"UNKNOWN")
    def test_unknown(self): self.assertEqual(normalize("lost in space"),"UNKNOWN")

if __name__=="__main__":
    unittest.main()
