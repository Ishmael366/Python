import unittest
from model import Session
class Behavior(unittest.TestCase):
 def test_inactivity_and_reset(self):
  s=Session();self.assertFalse(s.tick(100));s.update('first',10);self.assertFalse(s.tick(14.9));s.update('more',14);self.assertFalse(s.tick(18));self.assertTrue(s.tick(19));self.assertEqual(s.text,'');self.assertEqual(s.expirations,1);self.assertFalse(s.tick(25));s.update('new round',30);self.assertEqual(s.remaining(31),4)
