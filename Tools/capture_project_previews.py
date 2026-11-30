"""Capture the actual local application UIs using disposable preview records."""
from pathlib import Path
import os,sys,subprocess,tempfile,time,urllib.request,json
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
root=Path.cwd();out=root/'Previews';out.mkdir(exist_ok=True)
options=Options();options.add_argument('--headless=new');options.add_argument('--no-sandbox');options.add_argument('--disable-dev-shm-usage');options.add_argument('--mute-audio');options.add_argument('--window-size=1400,950');driver=webdriver.Chrome(options=options);manifest={}
projects=['python-056-studio-card','python-060-contact-desk','python-062-cafe-directory','python-064-movie-library','python-069-member-journal','python-096-forecast-window','python-097-workshop-shop']
try:
 for number,ident in enumerate(projects):
  folder=root/'Projects'/ident;port=8890+number
  with tempfile.TemporaryDirectory() as temporary:
   database=str(Path(temporary)/'preview.sqlite3');config={'DATABASE':('sqlite:///'+database if ident in {'python-062-cafe-directory','python-064-movie-library'} else database),'SECRET_KEY':'preview-only-disposable-not-a-user-secret'}
   seed=''
   if ident=='python-069-member-journal':seed="""import sqlite3
from werkzeug.security import generate_password_hash
with sqlite3.connect(app.config['DATABASE']) as c:
 c.execute('INSERT INTO users(name,email,password_hash) VALUES(?,?,?)',('Preview editor','preview@example.com',generate_password_hash('disposable-preview-only')))
 c.execute('INSERT INTO posts(title,body,author_id) VALUES(?,?,?)',('A place for considered stories','An original temporary preview entry. This journal brings published stories and member conversations together, with clear editorial ownership and a readable place to return.',1))
"""
   elif ident=='python-062-cafe-directory':seed="""from sqlalchemy import text
with app.extensions['record_engine'].begin() as c:
 c.execute(text('INSERT INTO items(name,location,wifi,power,coffee) VALUES(:name,:location,:wifi,:power,:coffee)'),[{'name':'Garden Room','location':'Temporary preview location','wifi':5,'power':4,'coffee':4},{'name':'The Workshop','location':'Temporary preview location','wifi':4,'power':5,'coffee':5}])
"""
   elif ident=='python-064-movie-library':seed="""from sqlalchemy import text
with app.extensions['record_engine'].begin() as c:
 c.execute(text('INSERT INTO items(title,year,rating,review) VALUES(:title,:year,:rating,:review)'),[{'title':'The Quiet Harbour','year':2024,'rating':8.5,'review':'An original fictional preview entry: a calm coastal story about finding a new direction.'},{'title':'Across the Map','year':2023,'rating':8,'review':'An original fictional preview entry for the collection interface.'}])
"""
   program='from app import create_app\napp=create_app('+repr(config)+')\n'+seed+f"app.run(host='127.0.0.1',port={port},debug=False)\n"
   process=subprocess.Popen([sys.executable,'-B','-c',program],cwd=folder,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True)
   try:
    url=f'http://127.0.0.1:{port}/'
    for attempt in range(100):
     if process.poll() is not None:raise RuntimeError(ident+': '+process.stderr.read()[-1200:])
     try:
      with urllib.request.urlopen(url,timeout=1) as response:
       if response.status==200:break
     except Exception:time.sleep(.1)
    else:raise TimeoutError(ident+' did not start')
    driver.get(url);driver.execute_async_script('const done=arguments[arguments.length-1]; document.fonts.ready.then(()=>done());');time.sleep(.35);driver.save_screenshot(str(out/(ident+'.png')));manifest[ident]={'image':'Previews/'+ident+'.png','caption':'Actual application interface with temporary preview records.' if seed else 'Actual application interface using its default local configuration.','temporary_records':bool(seed),'private_service_credentials_used':False};print('Captured',ident,flush=True)
   finally:
    process.terminate()
    try:process.communicate(timeout=5)
    except subprocess.TimeoutExpired:process.kill();process.communicate()
finally:driver.quit()
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
