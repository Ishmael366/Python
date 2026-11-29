import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        a=m.dots(2,2,10,1);self.assertEqual([(x,y)for x,y,c in a],[(-5,5),(5,5),(-5,-5),(5,-5)]);self.assertEqual(len(m.dots()),100)
        with self.assertRaises(ValueError):m.dots(0,2)

if __name__=="__main__":unittest.main()
