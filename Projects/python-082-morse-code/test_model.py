import unittest
from model import encode,decode
class Behavior(unittest.TestCase):
 def test_roundtrip(self):
  self.assertEqual(encode('SOS'),'... --- ...');self.assertEqual(decode(encode('Hello 2026')),'HELLO 2026')
  self.assertEqual(decode('  ...  --- ... / .-  '),'SOS A')
 def test_bad_input(self):
  with self.assertRaises(ValueError):encode('hello!')
  with self.assertRaises(ValueError):decode('.......')
