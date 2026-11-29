import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        g=m.Hangman('apple');self.assertEqual(g.guess('p'),'hit');self.assertEqual(g.display,'_ p p _ _')
        self.assertEqual(g.guess('z'),'miss');self.assertEqual(g.lives,5);self.assertEqual(g.guess('z'),'already guessed');self.assertEqual(g.lives,5)
        for c in 'ale':g.guess(c)
        self.assertTrue(g.won)

if __name__ == "__main__":unittest.main()
