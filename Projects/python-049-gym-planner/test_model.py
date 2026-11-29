import unittest
from model import matches
class Behavior(unittest.TestCase):
 def test_days_and_clock(self):
  self.assertTrue(matches('Today (Tue, Nov 24)','Time: 6:00 PM'));self.assertTrue(matches('Thursday, Nov 26','Time: 18:00'));self.assertFalse(matches('Wednesday, Nov 25','Time: 6:00 PM'));self.assertFalse(matches('Tuesday, Nov 24','Time: 7:00 AM'))
