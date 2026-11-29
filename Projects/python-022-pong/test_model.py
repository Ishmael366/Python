import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        p=m.Pong();p.serve();p.x=328;p.y=0;p.vx=6;p.tick();self.assertLess(p.vx,0)
        p.x=409;p.y=150;p.vx=6;p.tick();self.assertEqual(p.scores,[1,0]);self.assertTrue(p.serving)
        p.move('left',1000);self.assertEqual(p.left,220)

if __name__=="__main__":unittest.main()
