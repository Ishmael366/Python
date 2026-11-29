import unittest
from main import chart,build
from oauth import challenge
class Behavior(unittest.TestCase):
 def test_scrape_preview_and_private_creation(self):
  html='<li><h3 id="title-of-a-story">Fixture Song</h3><span class="c-label">Fixture Artist</span></li>';songs=chart(html);calls=[]
  def api(method,url,**kwargs):
   calls.append((method,url,kwargs))
   if '/search?' in url:return {'tracks':{'items':[{'uri':'spotify:track:fixture'}]}}
   if url.endswith('/me/playlists'):return {'id':'Fixture123'}
   return {'snapshot_id':'fixture'}
  result=build(songs*2,'2020-01-01','fixture',call=api);self.assertEqual(result['matched'],1);self.assertFalse(any(x[0]=='POST' for x in calls));calls.clear();self.assertTrue(build(songs,'2020-01-01','fixture',True,api)['written']);self.assertFalse(calls[1][2]['data']['public']);self.assertTrue(calls[-1][1].endswith('/items'))
 def test_pkce(self):self.assertEqual(challenge('dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk'),'E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM')
