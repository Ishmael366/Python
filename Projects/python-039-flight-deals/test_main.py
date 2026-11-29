import unittest,os
from unittest.mock import patch
from main import cheapest,search,check_sheet
class Behavior(unittest.TestCase):
 def test_prices_and_connecting_fallback(self):
  calls=[]
  offer={'price':80,'flights':[{'departure_airport':{'id':'LHR'},'arrival_airport':{'id':'AMS'}},{'departure_airport':{'id':'AMS'},'arrival_airport':{'id':'FCO'}}]}
  def fake(method,url,**kw):
   calls.append((url,kw));return {'prices':[{'iataCode':'FCO','lowestPrice':100,'city':'Rome'}]} if 'sheety' in url else {} if 'stops' in kw['params'] else {'other_flights':[offer]}
  with patch.dict(os.environ,{'SERPAPI_KEY':'fixture','SHEETY_PRICES_URL':'https://api.sheety.co/student/travel/prices','SHEETY_TOKEN':'fixture'}):
   deals=check_sheet('LHR','2026-12-20',call=fake);self.assertEqual(len(deals),1);self.assertEqual(deals[0]['stops'],1);self.assertFalse(deals[0]['message_sent']);self.assertEqual(len(calls),3)
 def test_no_offers(self):self.assertIsNone(cheapest({'best_flights':[]}))
