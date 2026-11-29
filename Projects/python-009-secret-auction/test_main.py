import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.winning_bid([('A','10.10'),('B','10.20')])[0],'B')
        self.assertEqual(m.winning_bid([('A',10),('B',10)])[0],'A')
        with self.assertRaises(ValueError):m.winning_bid([('A','Infinity')])

if __name__ == "__main__":unittest.main()
