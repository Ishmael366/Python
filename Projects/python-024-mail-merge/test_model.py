import unittest
import model as m

class Behavior(unittest.TestCase):
    def test_behavior(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory()as d:
         a=m.merge('Dear {{name}},\nWelcome.',['Alex','Alex','../../Sam'],d);self.assertEqual(len(a),3);self.assertEqual(len(set(a)),3);self.assertTrue(all(p.resolve().parent==Path(d).resolve()for p in a));self.assertIn('Alex',a[0].read_text())
        with self.assertRaises(ValueError):m.merge('Missing token',['A'],'.')

if __name__=="__main__":unittest.main()
