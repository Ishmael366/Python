import argparse,csv,time
from urllib.parse import urlparse,urljoin,urldefrag
from urllib.robotparser import RobotFileParser
from collections import deque
from bs4 import BeautifulSoup
from network import get

def parse(html,url):
 soup=BeautifulSoup(html,'html.parser');title=soup.title.get_text(' ',strip=True) if soup.title else '';links=[]
 for a in soup.select('a[href]'):
  value=urldefrag(urljoin(url,a['href']))[0]
  if urlparse(value).scheme in ('http','https'):links.append(value)
 return title,sorted(set(links))

def crawl(start,max_pages=10,delay=1,fetch=get,allowed=None,sleep=time.sleep):
 if urlparse(start).scheme!='https' or not 1<=max_pages<=100 or delay<1:raise ValueError('Use HTTPS, 1..100 pages and a delay of at least one second')
 origin=urlparse(start).netloc
 if allowed is None:
  robots=RobotFileParser();robots.set_url('https://'+origin+'/robots.txt')
  try:robots.parse(fetch(robots.url).decode().splitlines())
  except Exception:raise ValueError('Unable to read robots.txt; stopping instead of guessing permission')
  allowed=lambda url:robots.can_fetch('CoursePortfolio',url)
 queue=deque([start]);seen=set();rows=[]
 while queue and len(seen)<max_pages:
  url=queue.popleft()
  if url in seen or urlparse(url).netloc!=origin or not allowed(url):continue
  seen.add(url);sleep(delay)
  try:title,links=parse(fetch(url).decode('utf-8'),url);rows.append({'url':url,'title':title,'links':' | '.join(links),'error':''});queue.extend(x for x in links if x not in seen)
  except Exception as error:rows.append({'url':url,'title':'','links':'','error':type(error).__name__})
 return rows
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('url');p.add_argument('--pages',type=int,default=10);p.add_argument('--output',default='links.csv');a=p.parse_args();rows=crawl(a.url,a.pages)
 with open(a.output,'x',newline='',encoding='utf-8') as f:w=csv.DictWriter(f,fieldnames=['url','title','links','error']);w.writeheader();w.writerows(rows)
 print('Wrote',len(rows),'page records')
