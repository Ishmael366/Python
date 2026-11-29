import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.ending(['left','wait','yellow']),'Treasure found!')
        self.assertEqual(m.ending(['right','wait','yellow']),'The marsh closes the trail.')
        self.assertEqual(m.ending(['left']),'The journey is not finished.')

if __name__ == "__main__":unittest.main()
