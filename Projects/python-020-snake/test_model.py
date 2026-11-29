import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        import random,tempfile
        from pathlib import Path
        s=m.Snake(9,random.Random(1));s.food=(5,4);s.tick();self.assertEqual(s.score,1);self.assertEqual(len(s.body),4);s.turn('left');self.assertEqual(s.pending,'right');s.turn('up');s.turn('left');s.tick();self.assertEqual(s.body[0],(5,3))
        s.body=[(8,4),(7,4),(6,4)];s.direction=s.pending='right';s.tick();self.assertTrue(s.over)
        with tempfile.TemporaryDirectory()as d:
         p=Path(d)/'best.json';self.assertEqual(m.load_best(p),0);m.save_best(p,8);m.save_best(p,3);self.assertEqual(m.load_best(p),8)

if __name__=="__main__":unittest.main()
