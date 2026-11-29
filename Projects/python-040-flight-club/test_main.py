import unittest
from main import subscribers,messages
class Behavior(unittest.TestCase):
 def test_subscriber_validation_and_individual_mail(self):
  emails=subscribers({'users':[{'email':'one@example.com'},{'email':'ONE@example.com'},{'email':'two@example.com'}]});self.assertEqual(len(emails),2)
  msgs=messages([{'departure':'LHR','destination':'FCO','price':80,'stops':1}],emails,'sender@example.com');self.assertEqual(len(msgs),2);self.assertEqual(msgs[0]['To'],'one@example.com');self.assertNotIn('two@example.com',str(msgs[0]))
  with self.assertRaises(ValueError):subscribers({'users':[{'email':'bad\n@example.com'}]})

 def test_full_deal_to_email_flow(self):
  import os
  from unittest.mock import patch,MagicMock
  from main import run
  def fake(method,url,**kw):
   if url.endswith('/prices'):return {'prices':[{'iataCode':'FCO','lowestPrice':100}]}
   if url.endswith('/users'):return {'users':[{'email':'learner@example.com'}]}
   return {'best_flights':[{'price':80,'flights':[{'departure_airport':{'id':'LHR'},'arrival_airport':{'id':'FCO'}}]}]}
  env={'SERPAPI_KEY':'fixture','SHEETY_PRICES_URL':'https://api.sheety.co/student/travel/prices','SHEETY_USERS_URL':'https://api.sheety.co/student/travel/users','SHEETY_TOKEN':'fixture','SMTP_HOST':'smtp.example.com','SMTP_USER':'fixture','SMTP_PASSWORD':'fixture','SMTP_FROM':'sender@example.com'}
  factory=MagicMock();server=factory.return_value.__enter__.return_value
  with patch.dict(os.environ,env):
   result=run('LHR','2026-12-20',False,fake,factory);self.assertEqual(result['recipients'],1);factory.assert_not_called()
   result=run('LHR','2026-12-20',True,fake,factory);self.assertEqual(result['sent'],1);server.send_message.assert_called_once()
