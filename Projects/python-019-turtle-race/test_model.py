import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        class Fixed:
         def randint(self,a,b):return 9
        r=m.Race(10,Fixed());self.assertEqual(r.step(),[]);self.assertEqual(r.step(),list(range(6)));before=list(r.positions);r.step();self.assertEqual(r.positions,before)

if __name__=="__main__":unittest.main()
