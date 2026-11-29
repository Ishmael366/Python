import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.outcome('Rock','scissors'),'win')
        self.assertEqual(m.outcome('paper','scissors'),'lose')
        self.assertEqual(m.outcome('rock','rock'),'draw')
        with self.assertRaises(ValueError):m.outcome('lizard','rock')

if __name__ == "__main__":unittest.main()
