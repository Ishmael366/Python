import unittest
from datetime import datetime,timezone
from model import distance_km,dark,observe
class Behavior(unittest.TestCase):
 def test_geometry(self):
  self.assertLess(distance_km(0,179.9,0,-179.9),23);self.assertEqual(distance_km(0,0,0,0),0)
  with self.assertRaises(ValueError):distance_km(91,0,0,0)
 def test_visibility_inputs(self):
  def fetch(url):return {'latitude':0,'longitude':0} if 'wheretheiss' in url else {'status':'OK','results':{'sunrise':'2026-01-01T06:00:00+00:00','sunset':'2026-01-01T18:00:00+00:00'}}
  result=observe(0,0,fetch=fetch,now=datetime(2026,1,1,21,tzinfo=timezone.utc));self.assertTrue(result['possible_overhead_opportunity'])
  result=observe(0,0,fetch=fetch,now=datetime(2026,1,1,12,tzinfo=timezone.utc));self.assertFalse(result['possible_overhead_opportunity'])
