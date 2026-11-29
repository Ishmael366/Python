import os,json
from urllib.parse import urlencode
from urllib.request import Request,urlopen

def fetch(path,params=None):
 token=os.environ.get('TMDB_READ_TOKEN')
 if not token:raise ValueError('Set TMDB_READ_TOKEN from your own API application')
 request=Request('https://api.themoviedb.org/3/'+path+'?'+urlencode(params or {}),headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 with urlopen(request,timeout=20) as response:return json.load(response)
def search(query,call=fetch):
 if not query.strip() or len(query)>200:raise ValueError('Enter a film title up to 200 characters')
 return call('search/movie',{'query':query,'include_adult':'false'}).get('results',[])
def details(ident,call=fetch):
 if not str(ident).isdigit():raise ValueError('Invalid movie ID')
 item=call('movie/'+str(ident));release=item.get('release_date','');year=int(release[:4]) if release[:4].isdigit() else None
 if not year or not item.get('title'):raise ValueError('This movie has no supported title or release year')
 return {'title':item['title'],'year':year,'rating':0,'review':item.get('overview') or 'Add your review.'}
