import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(str(m.calculate('0.1','+','0.2')),'0.3')
        self.assertEqual(m.calculate(12,'/',4),3)
        with self.assertRaises(ValueError):m.calculate(1,'/',0)
        with self.assertRaises(ValueError):m.calculate(1,'**',2)

if __name__ == "__main__":unittest.main()
