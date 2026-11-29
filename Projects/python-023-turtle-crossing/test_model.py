import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        class Fixed:
         def random(self):return 1
        c=m.Crossing(Fixed());c.y=260;c.move();self.assertEqual(c.level,2);self.assertEqual(c.y,-260)
        c.cars=[[4,-260]];c.tick();self.assertTrue(c.over);old=c.y;c.move();self.assertEqual(c.y,old)

if __name__=="__main__":unittest.main()
