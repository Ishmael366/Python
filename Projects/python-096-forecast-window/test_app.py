import unittest
from app import create_app
class Behavior(unittest.TestCase):
 def test_forecast_and_escape(self):
  def fetch(url):return {'results':[{'name':'<script>','country':'Fixture','latitude':0,'longitude':0}]} if 'geocoding' in url else {'daily':{'time':['2026-01-01'],'temperature_2m_min':[1],'temperature_2m_max':[5],'precipitation_probability_max':[20],'weather_code':[3]}}
  c=create_app({'TESTING':True,'FETCH':fetch}).test_client();r=c.get('/?city=London');self.assertEqual(r.status_code,200);self.assertIn('1–5',r.get_data(as_text=True));self.assertIn(b'&lt;script&gt;',r.data)
 def test_no_city(self):self.assertEqual(create_app().test_client().get('/').status_code,200)
