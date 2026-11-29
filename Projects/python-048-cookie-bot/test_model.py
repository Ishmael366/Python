import unittest
from model import amount
class Behavior(unittest.TestCase):
 def test_amount(self):self.assertEqual(amount('1,234 cookies'),1234);self.assertEqual(amount('1.5 million'),1500000)
 def test_missing(self):
  with self.assertRaises(ValueError):amount('No amount')
