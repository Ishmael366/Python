import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        t=m.Timer(2,1,3);t.start();t.advance(2);self.assertEqual(t.phase,'Short break');t.advance(1);self.assertEqual(t.phase,'Work');t.advance(2+1+2+1+2);self.assertEqual(t.phase,'Long break');self.assertEqual(t.completed,4);t.pause();r=t.remaining;t.advance(100);self.assertEqual(t.remaining,r);t.reset();self.assertFalse(t.running)

if __name__=="__main__":unittest.main()
