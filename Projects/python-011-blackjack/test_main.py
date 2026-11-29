import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.score(['A','A','9']),21);self.assertEqual(m.score(['A','A','K']),12)
        self.assertEqual(m.result(['A','K'],['7','7','7']),'win')
        self.assertEqual(m.result(['K','Q','2'],['K','8']),'lose')
        self.assertEqual(m.result(['10','8'],['9','9']),'draw')

if __name__ == "__main__":unittest.main()
