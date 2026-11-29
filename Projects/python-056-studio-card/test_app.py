import unittest
from app import create_app
class Behavior(unittest.TestCase):
 def test_actual_route_and_styles(self):
  c=create_app({'TESTING':True}).test_client();r=c.get('/');self.assertEqual(r.status_code,200);self.assertIn(b'Daniel Nguyen',r.data);self.assertIn(b'https://github.com/Ishmael366',r.data);self.assertEqual(c.get('/static/style.css').status_code,200)
