import argparse,json,time,os
from urllib.parse import urlparse
from model import matches

def plan(driver,base='https://appbrewery.github.io/gym/',book=False,waitlist=False,target='18:00',email=None,password=None):
 from selenium.webdriver.common.by import By
 from selenium.webdriver.support.ui import WebDriverWait
 from selenium.webdriver.support import expected_conditions as EC
 from selenium.common.exceptions import TimeoutException,StaleElementReferenceException,NoSuchElementException
 if urlparse(base).hostname not in {'appbrewery.github.io','127.0.0.1','localhost'}:raise ValueError('This program targets the course practice gym, not real appointments')
 base=base.rstrip('/')+'/';wait=WebDriverWait(driver,30);driver.get(base);wait.until(EC.presence_of_element_located((By.ID,'home-page')));wait.until(lambda d:'Ready' in d.find_element(By.ID,'database-status-text').text);driver.get(base+'schedule/');wait.until(lambda d:d.find_elements(By.ID,'schedule-page') or d.find_elements(By.ID,'email-input'))
 if driver.find_elements(By.ID,'email-input'):
  driver.find_element(By.ID,'email-input').send_keys(email or os.environ.get('GYM_EMAIL','student@test.com'));driver.find_element(By.ID,'password-input').send_keys(password or os.environ.get('GYM_PASSWORD','password123'));driver.find_element(By.ID,'submit-button').click()
 wait.until(EC.presence_of_element_located((By.ID,'schedule-page')));wait.until(lambda d:d.find_element(By.ID,'schedule-page').get_attribute('data-loading')=='false')
 time.sleep(1)
 summary={'candidates':[],'booked':0,'waitlisted':0,'already_reserved':0,'full':0,'failed':0,'read_only':not book}
 cards=driver.find_elements(By.CSS_SELECTOR,'[id^="class-card-"]');ids=[c.get_attribute('data-class-id') for c in cards]
 for ident in ids:
  def card():return driver.find_element(By.ID,'class-card-'+ident)
  current=card();group=current.find_element(By.XPATH,"ancestor::*[starts-with(@id,'day-group-')][1]");label=group.find_element(By.CSS_SELECTOR,'[id^="day-title-"]').text;clock=current.find_element(By.ID,'class-time-'+ident).text
  if current.get_attribute('data-is-past-class')=='true' or not matches(label,clock,target=target):continue
  name=current.find_element(By.ID,'class-name-'+ident).text;summary['candidates'].append({'id':ident,'name':name,'day':label,'time':clock})
  if current.get_attribute('data-user-booked')=='true' or current.get_attribute('data-user-waitlisted')=='true':summary['already_reserved']+=1;continue
  if current.get_attribute('data-is-fully-booked')=='true' and not waitlist:summary['full']+=1;continue
  if not book:continue
  completed=False
  for attempt in range(5):
   current=card()
   if current.get_attribute('data-user-booked')=='true' or current.get_attribute('data-user-waitlisted')=='true':completed=True;break
   button=driver.find_element(By.ID,'book-button-'+ident)
   if not button.is_enabled():time.sleep(.25);continue
   driver.execute_script("arguments[0].scrollIntoView({block:'center'})",button);driver.execute_script('arguments[0].click()',button)
   try:
    WebDriverWait(driver,8,ignored_exceptions=(StaleElementReferenceException,NoSuchElementException)).until(lambda d:card().get_attribute('data-user-booked')=='true' or card().get_attribute('data-user-waitlisted')=='true' or bool(d.find_elements(By.ID,'class-error-'+ident)))
    current=card()
    if current.get_attribute('data-user-booked')=='true':summary['booked']+=1;completed=True;break
    if current.get_attribute('data-user-waitlisted')=='true':summary['waitlisted']+=1;completed=True;break
   except (TimeoutException,StaleElementReferenceException,NoSuchElementException):pass
   time.sleep(.5*(attempt+1))
  if not completed:
   summary['failed']+=1
   print('Unconfirmed practice class',ident,card().text,flush=True)
 if book:
  driver.get(base+'my-bookings/');wait.until(EC.presence_of_element_located((By.ID,'my-bookings-page')));wait.until(lambda d:d.find_element(By.ID,'my-bookings-page').get_attribute('data-loading')=='false');page=driver.find_element(By.ID,'my-bookings-page');confirmed=int(page.get_attribute('data-bookings-count'));listed=int(page.get_attribute('data-waitlist-count'));summary['verified_reservations']=confirmed+listed;summary['verification_passed']=confirmed>=summary['booked'] and listed>=summary['waitlisted']
 return summary
if __name__=='__main__':
 from browser import browser
 p=argparse.ArgumentParser();p.add_argument('--book',action='store_true');p.add_argument('--waitlist',action='store_true');p.add_argument('--time',default='18:00');p.add_argument('--visible',action='store_true');a=p.parse_args();driver=browser(a.visible)
 try:print(json.dumps(plan(driver,book=a.book,waitlist=a.waitlist,target=a.time),indent=2))
 finally:driver.quit()
