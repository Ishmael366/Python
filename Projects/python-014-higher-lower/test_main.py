import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(m.choose({'count':10},{'count':5},'a'));self.assertFalse(m.choose({'count':10},{'count':5},'b'))
        self.assertTrue(m.choose({'count':5},{'count':5},'a'))
        with self.assertRaises(ValueError):m.choose({'count':1},{'count':2},'c')

if __name__ == "__main__":unittest.main()
