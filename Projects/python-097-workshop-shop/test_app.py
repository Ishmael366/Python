import unittest,tempfile,re
from pathlib import Path
from app import create_app
class Behavior(unittest.TestCase):
 def setUp(self):self.temp=tempfile.TemporaryDirectory();self.app=create_app({'TESTING':True,'DATABASE':str(Path(self.temp.name)/'shop.sqlite3'),'ADMIN_EMAIL':'admin@example.com'});self.c=self.app.test_client()
 def tearDown(self):self.temp.cleanup()
 def token(self,client=None,path='/'):
  client=client or self.c;client.get(path)
  with client.session_transaction() as session:return session['csrf']
 def register(self,client,email):return client.post('/account/register',data={'csrf':self.token(client),'email':email,'password':'fixture-password'})
 def test_order_inventory_ownership_and_duplicate_submit(self):
  self.register(self.c,'buyer@example.com');token=self.token();self.assertEqual(self.c.post('/cart/1',data={'csrf':token,'quantity':2}).status_code,302);r=self.c.post('/checkout',data={'csrf':token});self.assertEqual(r.status_code,302);self.assertIn(b'$24.00',self.c.get(r.location).data)
  with self.app.extensions['db']() as db:self.assertEqual(db.execute('SELECT stock FROM products WHERE id=1').fetchone()[0],23)
  self.assertEqual(self.c.post('/checkout',data={'csrf':token}).status_code,409);other=self.app.test_client();self.register(other,'other@example.com');self.assertEqual(other.get(r.location).status_code,404);self.assertEqual(self.c.get('/admin/products').status_code,403)
 def test_stock_change_rolls_back(self):
  self.register(self.c,'buyer@example.com');token=self.token();self.c.post('/cart/1',data={'csrf':token,'quantity':20})
  with self.app.extensions['db']() as db:db.execute('UPDATE products SET stock=1 WHERE id=1')
  self.assertEqual(self.c.post('/checkout',data={'csrf':token}).status_code,409)
  with self.app.extensions['db']() as db:self.assertEqual(db.execute('SELECT COUNT(*) FROM orders').fetchone()[0],0)
  self.assertEqual(self.c.post('/cart/1',data={'quantity':1}).status_code,400)
