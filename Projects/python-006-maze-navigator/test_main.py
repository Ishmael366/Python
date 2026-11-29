import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.solve(['#####','#S G#','#####']),[(1,1),(1,2),(1,3)])
        self.assertIsNone(m.solve(['#####','#S#G#','#####']))
        with self.assertRaises(ValueError):m.solve(['S..','G'])

if __name__ == "__main__":unittest.main()
