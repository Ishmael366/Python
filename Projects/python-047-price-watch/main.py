import argparse,json,re
from decimal import Decimal,InvalidOperation
from bs4 import BeautifulSoup
from network import get
from mailer import send_mail

def product(html):
 soup=BeautifulSoup(html,'html.parser');offers=[];title=soup.title.get_text(' ',strip=True) if soup.title else 'Product'
 def visit(item):
  nonlocal title
  if isinstance(item,list):
   for value in item:visit(value)
  elif isinstance(item,dict):
   if item.get('@type')=='Product' or 'Product' in (item.get('@type') or []):
    title=item.get('name',title);values=item.get('offers',[]);values=values if isinstance(values,list) else [values]
    for offer in values:
     if isinstance(offer,dict) and 'price' in offer:offers.append((str(offer['price']),offer.get('priceCurrency','')))
   for key in ('@graph','mainEntity'):
    if key in item:visit(item[key])
 for script in soup.select('script[type="application/ld+json"]'):
  try:visit(json.loads(script.string or script.get_text()))
  except (ValueError,TypeError):continue
 if not offers:
  node=soup.select_one('#corePrice_feature_div .a-offscreen, #priceblock_ourprice, [itemprop="price"]')
  if node:offers.append((node.get('content') or node.get_text(' ',strip=True),''))
 if not offers:raise ValueError('No unambiguous product price found; page may require consent or block automated access')
 if len({c for _,c in offers if c})>1:raise ValueError('Multiple currencies in offers')
 amounts=[]
 for value,currency in offers:
  clean=re.sub(r'[^0-9.,]','',value)
  if ',' in clean and '.' not in clean:raise ValueError('Ambiguous localized price; configure a decimal-point storefront')
  amount=Decimal(clean.replace(',',''))
  if not amount.is_finite() or amount<=0:raise ValueError('Invalid price')
  amounts.append(amount)
 return {'title':title,'price':min(amounts),'currency':offers[0][1]}

def check(url,threshold,to=None,send=False,fetch=get,deliver=send_mail):
 limit=Decimal(str(threshold))
 if not limit.is_finite() or limit<=0:raise ValueError('Threshold must be positive')
 item=product(fetch(url).decode('utf-8'));item['below_target']=item['price']<limit;item['sent']=False
 if item['below_target'] and to:
  deliver(to,'Price drop: '+item['title'],f"{item['title']} is {item['currency']} {item['price']}\n{url}",send=send);item['sent']=send
 return item
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('url');p.add_argument('threshold');p.add_argument('--to');p.add_argument('--send',action='store_true');a=p.parse_args()
 if a.send and not a.to:p.error('--send requires --to')
 print(json.dumps(check(a.url,a.threshold,a.to,a.send),default=str,indent=2))
