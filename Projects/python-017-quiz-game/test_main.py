import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        q=m.Quiz([{'question':'A','answer':True},{'question':'B','answer':False}]);self.assertTrue(q.submit(True));self.assertFalse(q.submit(True));self.assertEqual(q.score,1);self.assertEqual(q.position,2)
        with self.assertRaises(ValueError):q.submit(False)
        with self.assertRaises(ValueError):m.Quiz([{'question':'A','answer':'false'}])
        self.assertFalse(m.parse_answer('FALSE'))

if __name__ == "__main__":unittest.main()
