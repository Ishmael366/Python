import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual([str(x) for x in m.split_bill('10','0',3)],['3.34','3.33','3.33'])
        self.assertEqual(str(sum(m.split_bill('150','12',5))),'168.0')
        with self.assertRaises(ValueError):m.split_bill('NaN',10,2)
        with self.assertRaises(ValueError):m.split_bill(10,10,0)

if __name__ == "__main__":unittest.main()
