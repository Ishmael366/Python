import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        import random,string
        p=m.generate(12,4,3,random.Random(12))
        self.assertEqual(len(p),19);self.assertEqual(sum(c in string.ascii_letters for c in p),12);self.assertEqual(sum(c.isdigit() for c in p),4)
        with self.assertRaises(ValueError):m.generate(-1,2,3)

if __name__ == "__main__":unittest.main()
