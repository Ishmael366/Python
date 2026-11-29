import unittest,tempfile
from pathlib import Path
from model import duplicates
class Behavior(unittest.TestCase):
 def test_same_size_different_content_and_identical(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);(p/'a').write_text('one');(p/'b').write_text('two');(p/'copy').write_text('one');before={x.name:x.read_bytes() for x in p.iterdir()};result=duplicates(p);self.assertEqual(len(result['groups']),1);self.assertEqual(len(result['groups'][0]['files']),2);self.assertEqual({x.name:x.read_bytes() for x in p.iterdir()},before)
