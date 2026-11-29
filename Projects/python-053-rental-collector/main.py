import argparse,csv,time
from urllib.parse import urljoin,urlparse
from bs4 import BeautifulSoup
from network import get

def listings(html,base):
 soup=BeautifulSoup(html,'html.parser');rows=[];seen=set()
 for card in soup.select('[data-test="property-card"], article'):
  address=card.select_one('[data-test="property-card-addr"], address');price=card.select_one('[data-test="property-card-price"]');link=card.select_one('a[href]')
  if not (address and price and link):continue
  href=urljoin(base,link['href']);address=address.get_text(' ',strip=True);key=(address,href)
  if urlparse(href).scheme not in ('http','https') or key in seen:continue
  seen.add(key);rows.append({'address':address,'price':price.get_text(' ',strip=True),'url':href})
 if not rows:raise ValueError('No supported listing cards found; inspect the source markup')
 return rows

def export(rows,path):
 with open(path,'x',newline='',encoding='utf-8') as f:w=csv.DictWriter(f,fieldnames=['address','price','url']);w.writeheader();w.writerows(rows)

def submit_form(driver,rows,url,selectors,submit=False):
 if not submit:raise ValueError('Explicit submit=True is required for your own form')
 from selenium.webdriver.common.by import By
 from selenium.webdriver.support.ui import WebDriverWait
 from selenium.webdriver.support import expected_conditions as EC
 for row in rows:
  driver.get(url);wait=WebDriverWait(driver,15)
  for key in ('address','price','url'):wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,selectors[key]))).send_keys(row[key])
  wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,selectors['submit']))).click();wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,selectors['confirmation'])));time.sleep(1)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--url',default='https://appbrewery.github.io/Zillow-Clone/');p.add_argument('--output',default='rentals.csv');a=p.parse_args();rows=listings(get(a.url).decode(),a.url);export(rows,a.output);print(f'Exported {len(rows)} distinct listings to {a.output}; no forms submitted.')
