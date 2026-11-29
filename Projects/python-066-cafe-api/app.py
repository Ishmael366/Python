import os,secrets,sqlite3,random
from pathlib import Path
from contextlib import contextmanager
from urllib.parse import urlparse
from flask import Flask,request,jsonify

def create_app(config=None):
 app=Flask(__name__);app.config.update(DATABASE=str(Path(__file__).with_name('cafes.sqlite3')),API_KEY=os.environ.get('CAFE_API_KEY',''),MAX_CONTENT_LENGTH=16384)
 if config:app.config.update(config)
 @contextmanager
 def db():
  c=sqlite3.connect(app.config['DATABASE']);c.row_factory=sqlite3.Row
  try:
   with c:yield c
  finally:c.close()
 with db() as c:c.execute('CREATE TABLE IF NOT EXISTS cafes(id INTEGER PRIMARY KEY,name TEXT NOT NULL,location TEXT NOT NULL,map_url TEXT NOT NULL,seats TEXT NOT NULL,has_wifi INTEGER NOT NULL,has_sockets INTEGER NOT NULL,coffee_price TEXT NOT NULL)')
 def auth():
  expected=app.config['API_KEY'];provided=request.headers.get('Authorization','').removeprefix('Bearer ')
  return bool(expected) and secrets.compare_digest(provided,expected)
 def validate(data,partial=False):
  fields={'name','location','map_url','seats','has_wifi','has_sockets','coffee_price'}
  if not isinstance(data,dict) or not data or set(data)-fields:raise ValueError('Provide supported cafe fields')
  if not partial and fields-set(data):raise ValueError('Provide all cafe fields')
  result={}
  for k,v in data.items():
   if k in {'has_wifi','has_sockets'}:
    if type(v) is not bool:raise ValueError(k+' must be boolean')
    result[k]=int(v)
   else:
    if not isinstance(v,str) or not v.strip() or len(v)>300:raise ValueError(k+' needs text up to 300 characters')
    if k=='map_url' and urlparse(v).scheme!='https':raise ValueError('map_url must use HTTPS')
    result[k]=v.strip()
  return result
 def serial(row):
  d=dict(row)
  for key in ['has_wifi','has_sockets']:d[key]=bool(d[key])
  return d
 @app.get('/')
 def docs():return jsonify(name='Cafe Atlas API',routes={'GET /all':'All cafes','GET /random':'A random cafe','GET /search?loc=LOCATION':'Filter location','POST /cafes':'Create (Bearer token)','PUT /cafes/ID':'Replace (Bearer token)','PATCH /cafes/ID':'Update fields (Bearer token)','DELETE /cafes/ID':'Delete (Bearer token)'},fields=['name','location','map_url','seats','has_wifi','has_sockets','coffee_price'])
 @app.get('/all')
 @app.get('/cafes')
 def all_cafes():
  with db() as c:rows=c.execute('SELECT * FROM cafes ORDER BY id').fetchall()
  return jsonify(cafes=[serial(row) for row in rows])
 @app.get('/random')
 def random_cafe():
  with db() as c:rows=c.execute('SELECT * FROM cafes').fetchall()
  return (jsonify(cafe=serial(random.choice(rows))),200) if rows else (jsonify(error='No cafes available'),404)
 @app.get('/search')
 def search():
  location=request.args.get('loc','').strip()
  if not location:return jsonify(error='Provide loc'),400
  with db() as c:rows=c.execute('SELECT * FROM cafes WHERE lower(location)=lower(?)',(location,)).fetchall()
  return jsonify(cafes=[serial(row) for row in rows])
 @app.route('/cafes',methods=['POST'])
 @app.route('/cafes/<int:ident>',methods=['PUT','PATCH','DELETE'])
 def mutate(ident=None):
  if not auth():return jsonify(error='Authorized API token required'),401
  if request.method=='DELETE':
   with db() as c:changed=c.execute('DELETE FROM cafes WHERE id=?',(ident,)).rowcount
   return ('',204) if changed else (jsonify(error='Cafe not found'),404)
  try:data=validate(request.get_json(silent=True),request.method=='PATCH')
  except ValueError as e:return jsonify(error=str(e)),400
  with db() as c:
   if request.method=='POST':
    names=list(data);ident=c.execute('INSERT INTO cafes('+','.join(names)+') VALUES ('+','.join('?' for _ in names)+')',list(data.values())).lastrowid
   else:
    changed=c.execute('UPDATE cafes SET '+','.join(k+'=?' for k in data)+' WHERE id=?',list(data.values())+[ident]).rowcount
    if not changed:return jsonify(error='Cafe not found'),404
   row=c.execute('SELECT * FROM cafes WHERE id=?',(ident,)).fetchone()
  return jsonify(cafe=serial(row)),201 if request.method=='POST' else 200
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
