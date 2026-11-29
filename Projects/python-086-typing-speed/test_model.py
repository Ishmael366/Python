import unittest
from model import score
class Behavior(unittest.TestCase):
 def test_scoring(self):
  self.assertEqual(score('hello','hello',60)['wpm'],1);self.assertEqual(score('hello','hxllo',60)['accuracy'],80);self.assertEqual(score('hello','helloXYZ',60)['accuracy'],62.5)
  with self.assertRaises(ValueError):score('a','a',0)
