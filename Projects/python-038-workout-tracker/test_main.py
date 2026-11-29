import unittest,os
from unittest.mock import patch
from datetime import datetime
from main import run,workout_rows
class Behavior(unittest.TestCase):
 def test_parse_and_sheet_root(self):
  calls=[]
  def fake(method,url,**kw):calls.append((url,kw));return {'exercises':[{'name':'running','duration_min':30,'nf_calories':250}]} if 'nutritionix' in url else {'workout':{'id':2}}
  env={'NUTRITIONIX_APP_ID':'fixture','NUTRITIONIX_API_KEY':'fixture','SHEETY_URL':'https://api.sheety.co/student/fitness/workouts','SHEETY_TOKEN':'fixture'}
  with patch.dict(os.environ,env):
   self.assertFalse(run('ran for 30 minutes',call=fake)['written']);self.assertEqual(len(calls),1);self.assertTrue(run('ran for 30 minutes',True,fake)['written']);self.assertEqual(calls[-1][1]['data']['workout']['exercise'],'Running')
 def test_empty(self):
  with self.assertRaises(ValueError):workout_rows({})
