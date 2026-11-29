import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(str(m.convert(5)),'8.046720');self.assertEqual(m.convert('1.609344','km_to_miles'),1)
        with self.assertRaises(ValueError):m.convert(-1)

if __name__=="__main__":unittest.main()
