import unittest,os
from unittest.mock import patch
from main import precipitation,run
class Behavior(unittest.TestCase):
 def test_time_window(self):
  data={'list':[{'dt':999,'weather':[{'id':500}]},{'dt':1001,'weather':[{'id':800}]},{'dt':2000,'weather':[{'id':601}]},{'dt':50000,'weather':[{'id':500}]}]}
  self.assertEqual([x['dt'] for x in precipitation(data,1000)],[2000])
 def test_read_only_and_explicit_send(self):
  calls=[]
  def fake(method,url,**kw):
   calls.append((method,url,kw));return {'list':[{'dt':1001,'weather':[{'id':500}]}]} if method=='GET' else {'sid':'fixture-message'}
  env={'OPENWEATHER_API_KEY':'fixture','TWILIO_ACCOUNT_SID':'AC123','TWILIO_AUTH_TOKEN':'fixture','TWILIO_FROM':'+10000000000','TWILIO_TO':'+10000000001'}
  with patch.dict(os.environ,env):
   self.assertFalse(run(0,0,call=fake,now=1000)['message_sent']);self.assertEqual(len(calls),1);self.assertTrue(run(0,0,True,fake,1000)['message_sent']);self.assertEqual(calls[-1][2]['form']['To'],'+10000000001')
