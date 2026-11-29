import unittest,tempfile
from pathlib import Path
from app import create_app
class Integration(unittest.TestCase):
 def test_search_and_import(self):
  def fetch(path,params=None):return {'results':[{'id':42,'title':'Fixture Film','release_date':'2000-01-01','overview':'Fixture synopsis'}]} if path=='search/movie' else {'title':'Fixture Film','release_date':'2000-01-01','overview':'Fixture synopsis'}
  with tempfile.TemporaryDirectory() as d:
   app=create_app({'TESTING':True,'DATABASE':'sqlite:///'+str(Path(d)/'films.sqlite3'),'MOVIE_FETCH':fetch});c=app.test_client();self.assertIn(b'Fixture Film',c.get('/discover?q=Fixture').data)
   with c.session_transaction() as session:token=session['csrf']
   self.assertEqual(c.post('/discover',data={'csrf':token,'movie_id':42}).status_code,302);self.assertEqual(c.get('/api/items').json[0]['title'],'Fixture Film')
