import argparse,json,time
from urllib.parse import urlparse
from model import amount

def play(driver,base='https://appbrewery.github.io/cookie-clicker-original/',seconds=60,interval=.08):
 from selenium.webdriver.common.by import By
 from selenium.webdriver.support.ui import WebDriverWait
 from selenium.webdriver.support import expected_conditions as EC
 if urlparse(base).hostname not in {'appbrewery.github.io','127.0.0.1','localhost'}:raise ValueError('Use the official course practice game or a local copy')
 if not 1<=seconds<=3600 or not .03<=interval<=1:raise ValueError('Use a bounded duration and click interval')
 driver.get(base);wait=WebDriverWait(driver,30);wait.until(EC.element_to_be_clickable((By.ID,'bigCookie')));deadline=time.monotonic()+seconds;next_shop=time.monotonic()+2;clicks=0;purchases=0
 while time.monotonic()<deadline:
  driver.find_element(By.ID,'bigCookie').click();clicks+=1
  if time.monotonic()>=next_shop:
   affordable=driver.find_elements(By.CSS_SELECTOR,'#products .product.enabled')
   if affordable:
    affordable[-1].click();purchases+=1
   next_shop=time.monotonic()+2
  time.sleep(interval)
 return {'clicks':clicks,'purchases':purchases,'cookies_display':driver.find_element(By.ID,'cookies').text}
if __name__=='__main__':
 from browser import browser
 p=argparse.ArgumentParser();p.add_argument('--seconds',type=float,default=60);p.add_argument('--visible',action='store_true');a=p.parse_args();driver=browser(a.visible)
 try:print(json.dumps(play(driver,seconds=a.seconds),indent=2))
 finally:driver.quit()
