import unittest
from app import create_app
class Behavior(unittest.TestCase):
 def test_round_and_validation(self):
  c=create_app({'TESTING':True,'SECRET_KEY':'test-only'}).test_client();self.assertEqual(c.get('/').status_code,200)
  with c.session_transaction() as s:s['number']=50;token=s['csrf']
  self.assertIn(b'Go higher',c.post('/',data={'guess':'20','csrf':token}).data)
  self.assertIn(b'Go lower',c.post('/',data={'guess':'70','csrf':token}).data)
  self.assertIn(b'You found it',c.post('/',data={'guess':'50','csrf':token}).data)
  self.assertEqual(c.post('/',data={'guess':'50'}).status_code,400)
  with c.session_transaction() as s:self.assertEqual(s['attempts'],3)
  self.assertEqual(c.post('/',data={'action':'restart','csrf':token}).status_code,302)
