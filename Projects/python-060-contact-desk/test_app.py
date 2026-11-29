import unittest,re
from unittest.mock import Mock
from app import create_app
class Behavior(unittest.TestCase):
 def test_delivery_gate_csrf_and_validation(self):
  deliver=Mock();app=create_app({'TESTING':True,'DELIVER':deliver,'CONTACT_TO':'owner@example.com'});c=app.test_client();token=re.search('name="csrf" value="([^"]+)"',c.get('/').text)[1];data={'csrf':token,'name':'Fixture','email':'reader@example.com','message':'A fixture contact message'};self.assertEqual(c.post('/',data={}).status_code,400);self.assertEqual(c.post('/',data=data).status_code,400);deliver.assert_not_called();app.config['MAIL_ENABLED']=True;self.assertEqual(c.post('/',data=data).status_code,200);deliver.assert_called_once();self.assertTrue(deliver.call_args.kwargs['send'])
