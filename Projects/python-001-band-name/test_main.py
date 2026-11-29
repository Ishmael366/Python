import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.band_name('  Glen Burnie ',' Comet '),'Glen Burnie Comet')
        with self.assertRaises(ValueError):m.band_name('','Comet')

if __name__ == "__main__":unittest.main()
