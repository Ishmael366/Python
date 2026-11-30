import argparse,time,io
from PIL import Image
from model import obstacle

def play(driver,seconds=60):
 if not 1<=seconds<=600:raise ValueError('Run time must be 1–600 seconds')
 from selenium.webdriver.common.by import By
 from selenium.webdriver.common.keys import Keys
 from selenium.webdriver.support.ui import WebDriverWait
 from selenium.webdriver.support import expected_conditions as EC
 from selenium.common.exceptions import WebDriverException
 try:driver.get('chrome://dino/')
 except WebDriverException as error:
  if 'ERR_INTERNET_DISCONNECTED' not in str(error):raise
 body=driver.find_element(By.TAG_NAME,'body');body.send_keys(Keys.SPACE);canvas=WebDriverWait(driver,15).until(EC.presence_of_element_located((By.CSS_SELECTOR,'canvas.runner-canvas')));deadline=time.monotonic()+seconds;jumps=0;last_jump=0;frames=0
 while time.monotonic()<deadline:
  image=Image.open(io.BytesIO(canvas.screenshot_as_png));frames+=1;now=time.monotonic()
  if obstacle(image) and now-last_jump>.6:body.send_keys(Keys.ARROW_UP);last_jump=now;jumps+=1
  time.sleep(.04)
 return {'frames_observed':frames,'jumps':jumps,'seconds':seconds,'target':'Actual built-in Chrome dinosaur game','limitation':'Pixel look-ahead is a heuristic; it does not guarantee survival at every speed or obstacle pattern.'}
if __name__=='__main__':
 from browser import browser
 p=argparse.ArgumentParser();p.add_argument('--seconds',type=int,default=60);p.add_argument('--visible',action='store_true');a=p.parse_args();driver=browser(a.visible)
 try:print(play(driver,a.seconds))
 finally:driver.quit()
