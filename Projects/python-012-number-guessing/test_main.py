import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        g=m.GuessGame(42,2);self.assertEqual(g.guess(50),'too high');self.assertEqual(g.remaining,1);self.assertEqual(g.guess(42),'correct');self.assertTrue(g.won)
        with self.assertRaises(ValueError):g.guess(42)
        g=m.GuessGame(1,5)
        with self.assertRaises(ValueError):g.guess(0)
        self.assertEqual(g.remaining,5)

if __name__ == "__main__":unittest.main()
