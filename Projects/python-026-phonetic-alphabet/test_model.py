import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.spell('Ax'),['Alfa','X-ray']);self.assertEqual(m.spell('a b'),['Alfa','Bravo'])
        with self.assertRaises(ValueError):m.spell('123')

if __name__=="__main__":unittest.main()
