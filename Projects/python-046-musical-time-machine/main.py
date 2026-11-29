import argparse,os,json,re
from datetime import date
from urllib.parse import urlencode
from urllib.request import Request,urlopen
from bs4 import BeautifulSoup
from api import request

def chart(html):
 soup=BeautifulSoup(html,'html.parser');songs=[];seen=set()
 for title in soup.select('li h3#title-of-a-story, .chart-element__information__song, [data-song-title]'):
  name=title.get('data-song-title') or title.get_text(' ',strip=True);parent=title.find_parent('li');artist=''
  if parent:
   candidates=parent.select('span.c-label, .chart-element__information__artist');artist=next((x.get_text(' ',strip=True) for x in candidates if x.get_text(' ',strip=True) and not x.get_text(strip=True).isdigit()),'')
  if not artist:
   parent=title.find_parent(class_='chart-element__information');node=parent.select_one('.chart-element__information__artist') if parent else None;artist=node.get_text(' ',strip=True) if node else ''
  if name and (name,artist) not in seen:seen.add((name,artist));songs.append({'title':name,'artist':artist})
 if not songs:raise ValueError('No chart songs found; source markup may have changed or automated access may be blocked')
 return songs[:100]

def scrape(day):
 date.fromisoformat(day);url='https://www.billboard.com/charts/hot-100/'+day+'/'
 with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0 (educational personal chart lookup)'}),timeout=20) as response:html=response.read(4000000).decode()
 return chart(html)

def build(songs,day,token,write=False,call=request):
 date.fromisoformat(day);headers={'Authorization':'Bearer '+token};uris=[];unmatched=[]
 for song in songs:
  query='track:'+song['title']+(' artist:'+song['artist'] if song['artist'] else '')
  result=call('GET','https://api.spotify.com/v1/search?'+urlencode({'q':query,'type':'track','limit':1}),headers=headers);items=result.get('tracks',{}).get('items',[])
  if items:
   uri=items[0]['uri']
   if uri not in uris:uris.append(uri)
  else:unmatched.append(song)
 result={'matched':len(uris),'unmatched':unmatched,'written':False}
 if not write:return result
 if not uris:raise ValueError('No tracks matched; no empty playlist created')
 playlist=call('POST','https://api.spotify.com/v1/me/playlists',data={'name':day+' Time Machine','public':False,'description':'A personal journey through the charts.'},headers=headers);ident=playlist['id']
 if not re.fullmatch(r'[A-Za-z0-9]+',ident):raise ValueError('Unexpected playlist identifier')
 try:
  for offset in range(0,len(uris),100):call('POST','https://api.spotify.com/v1/playlists/'+ident+'/items',data={'uris':uris[offset:offset+100]},headers=headers)
 except Exception as error:raise RuntimeError('Playlist was created but adding songs failed. Review it in Spotify before retrying to avoid duplicates.') from error
 return {**result,'written':True,'playlist_url':playlist.get('external_urls',{}).get('spotify','https://open.spotify.com/playlist/'+ident)}
if __name__=='__main__':
 from oauth import authorize
 p=argparse.ArgumentParser();p.add_argument('date');p.add_argument('--resolve',action='store_true');p.add_argument('--write',action='store_true');a=p.parse_args();songs=scrape(a.date)
 if a.resolve or a.write:
  token=os.environ.get('SPOTIFY_ACCESS_TOKEN') or authorize(os.environ.get('SPOTIFY_CLIENT_ID'));print(json.dumps(build(songs,a.date,token,a.write),indent=2))
 else:print(json.dumps({'songs':songs,'written':False},indent=2))
