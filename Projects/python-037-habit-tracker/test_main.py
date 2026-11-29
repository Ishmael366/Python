import unittest,os
from unittest.mock import patch
from main import mutate,pixel_url
class Behavior(unittest.TestCase):
 def test_pixel_lifecycle(self):
  calls=[]
  def fake(method,url,**kw):calls.append((method,url,kw));return {'isSuccess':True}
  with patch.dict(os.environ,{'PIXELA_TOKEN':'fixture'}):
   self.assertFalse(mutate('add','student','reading','20261129','2',call=fake)['written']);self.assertEqual(calls,[])
   for action in ['add','update','delete']:self.assertTrue(mutate(action,'student','reading','20261129','3',True,fake)['written'])
  self.assertEqual([x[0] for x in calls],['POST','PUT','DELETE']);self.assertTrue(calls[-1][1].endswith('/20261129'))
 def test_validation(self):
  with self.assertRaises(ValueError):pixel_url('../bad','reading')
  with self.assertRaises(ValueError):pixel_url('student','reading','20260230')
