import unittest,os
from unittest.mock import patch
from main import movement,run
class Behavior(unittest.TestCase):
 def test_trading_days_and_threshold(self):
  calls=[]
  def fake(method,url,**kw):
   calls.append(url)
   return {'Time Series (Daily)':{'2026-11-27':{'4. close':'106'},'2026-11-25':{'4. close':'100'}}} if 'alphavantage' in url else {'status':'ok','articles':[{'title':'Fixture headline','url':'https://example.com/story'}]}
  with patch.dict(os.environ,{'ALPHAVANTAGE_API_KEY':'fixture','NEWS_API_KEY':'fixture'}):
   result=run('TEST','Example Company',call=fake);self.assertEqual(result['percent_change'],'6.00');self.assertFalse(result['message_sent']);self.assertEqual(len(result['articles']),1)
 def test_bad_data(self):
  with self.assertRaises(ValueError):movement({'Time Series (Daily)':{}})
