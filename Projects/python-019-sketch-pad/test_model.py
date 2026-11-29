import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        s=m.Sketch();s.move(10);s.turn(90);s.move(10);self.assertAlmostEqual(s.x,10);self.assertAlmostEqual(s.y,10);self.assertEqual(len(s.lines),2);s.clear();self.assertEqual(s.lines,[]);self.assertEqual(s.heading,0)

if __name__=="__main__":unittest.main()
