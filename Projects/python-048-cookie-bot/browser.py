import os,shutil
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

def browser(visible=False):
 options=webdriver.ChromeOptions()
 if not visible:options.add_argument('--headless=new')
 options.add_argument('--window-size=1280,900');options.add_argument('--mute-audio');options.add_argument('--disable-dev-shm-usage')
 binary=os.environ.get('CHROME_BINARY')
 if binary:options.binary_location=binary
 driver_path=os.environ.get('CHROMEDRIVER_PATH') or shutil.which('chromedriver')
 driver=webdriver.Chrome(service=Service(driver_path) if driver_path else Service(),options=options);driver.set_page_load_timeout(40);return driver
