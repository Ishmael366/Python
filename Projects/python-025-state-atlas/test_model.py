import unittest,tempfile,pandas as pd
from pathlib import Path
from model import Atlas
class Behavior(unittest.TestCase):
 def test_case_dedup_and_export(self):
  a=Atlas();self.assertEqual(a.answer(' new york ')[0][0],'New York');self.assertIsNone(a.answer('NEW YORK')[0]);self.assertEqual(len(a.found),1)
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'missed.csv';a.save_missed(path);frame=pd.read_csv(path);self.assertEqual(len(frame),49);self.assertNotIn('New York',frame.state.tolist())
