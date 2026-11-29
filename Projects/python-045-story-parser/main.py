import argparse,json
from urllib.parse import urljoin,urlparse
from bs4 import BeautifulSoup

def extract(html,base='https://example.com/',selector='article'):
 soup=BeautifulSoup(html,'html.parser');results=[];seen=set()
 for item in soup.select(selector):
  heading=item.select_one('h1,h2,h3');link=(heading.find('a',href=True) if heading else None) or item.find('a',href=True)
  title=(heading or link).get_text(' ',strip=True) if heading or link else ''
  if not title or not link:continue
  address=urljoin(base,link['href'])
  if urlparse(address).scheme not in ('http','https') or address in seen:continue
  seen.add(address);summary=item.find('p');results.append({'title':title,'url':address,'summary':summary.get_text(' ',strip=True) if summary else ''})
 return results

def main():
 parser=argparse.ArgumentParser(description='Extract story metadata from your own saved HTML; no crawling or downloads.')
 parser.add_argument('html');parser.add_argument('--base',default='https://example.com/');parser.add_argument('--selector',default='article');args=parser.parse_args()
 with open(args.html,encoding='utf-8') as f:rows=extract(f.read(),args.base,args.selector)
 print(json.dumps(rows,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
