import os,secrets
from contextlib import contextmanager
from pathlib import Path
from flask import Flask,render_template,request,session,redirect,url_for,abort,jsonify
from sqlalchemy import create_engine,MetaData,Table,Column,Integer,Float,String,Text,select,insert,update,delete
CONFIG={'title': 'Picture House', 'tagline': 'A collection of memorable films.', 'item': 'Movie', 'fields': [('title', 'Title', 'text', 200), ('year', 'Release year', 'number', 2100), ('rating', 'Rating out of 10', 'number', 10), ('review', 'Your review', 'textarea', 5000)], 'order': 'rating', 'descending': True}

def create_app(test_config=None):
 app=Flask(__name__);app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),DATABASE='sqlite:///'+str(Path(__file__).with_name('records.sqlite3')),MAX_CONTENT_LENGTH=32768,SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax')
 if test_config:app.config.update(test_config)
 engine=create_engine(app.config['DATABASE']);meta=MetaData();fields=CONFIG['fields'];items=Table('items',meta,Column('id',Integer,primary_key=True),*[Column(name,Float if kind=='number' else Text,nullable=False) for name,label,kind,limit in fields]);meta.create_all(engine);app.extensions['record_engine']=engine
 def validated(data):
  result={}
  for name,label,kind,limit in fields:
   value=str(data.get(name,'')).strip()
   if kind=='number':
    try:value=float(value)
    except ValueError:raise ValueError(label+' must be a number')
    import math
    if not math.isfinite(value) or not 0<=value<=limit:raise ValueError(label+' is outside its allowed range')
    if name=='year' and (value<1888 or not value.is_integer()):raise ValueError('Use a release year from 1888 to 2100')
   elif not value or len(value)>limit:raise ValueError(label+' is required (maximum '+str(limit)+' characters)')
   result[name]=value
  return result
 @app.before_request
 def check_token():
  if 'csrf' not in session:session['csrf']=secrets.token_hex(24)
  if request.method=='POST' and not secrets.compare_digest(session['csrf'],request.form.get('csrf','')):abort(400)
 @app.get('/')
 def index():
  query=request.args.get('q','').strip()[:200];stmt=select(items)
  if query:stmt=stmt.where(items.c[fields[0][0]].icontains(query,autoescape=True))
  order=items.c[CONFIG['order']];stmt=stmt.order_by(order.desc() if CONFIG['descending'] else order.asc(),items.c.id.desc())
  with engine.connect() as c:rows=[dict(x) for x in c.execute(stmt).mappings()]
  return render_template('index.html',cfg=CONFIG,rows=rows,query=query)
 @app.route('/new',methods=['GET','POST'])
 @app.route('/items/<int:item_id>/edit',methods=['GET','POST'])
 def editor(item_id=None):
  row={};error=''
  if item_id is not None:
   with engine.connect() as c:found=c.execute(select(items).where(items.c.id==item_id)).mappings().first()
   if not found:abort(404)
   row=dict(found)
  if request.method=='POST':
   try:
    values=validated(request.form)
    with engine.begin() as c:
     if item_id is None:c.execute(insert(items).values(**values))
     else:c.execute(update(items).where(items.c.id==item_id).values(**values))
    return redirect(url_for('index'))
   except ValueError as e:error=str(e);row=dict(request.form)
  return render_template('editor.html',cfg=CONFIG,row=row,error=error),400 if error else 200
 @app.post('/items/<int:item_id>/delete')
 def remove(item_id):
  with engine.begin() as c:
   result=c.execute(delete(items).where(items.c.id==item_id))
   if not result.rowcount:abort(404)
  return redirect(url_for('index'))
 @app.get('/api/items')
 def api_items():
  with engine.connect() as c:rows=[dict(x) for x in c.execute(select(items).order_by(items.c.id)).mappings()]
  return jsonify(rows)
 @app.route('/discover',methods=['GET','POST'])
 def discover():
  from movie_api import search,details
  error='';results=[];query=request.values.get('q','')
  try:
   if request.method=='POST':
    values=validated(details(request.form.get('movie_id',''),app.config.get('MOVIE_FETCH',__import__('movie_api').fetch)))
    with engine.begin() as c:c.execute(insert(items).values(**values))
    return redirect(url_for('index'))
   if query:results=search(query,app.config.get('MOVIE_FETCH',__import__('movie_api').fetch))
  except ValueError as e:error=str(e)
  except Exception:error='Movie service is unavailable. Please try later.'
  return render_template('discover.html',cfg=CONFIG,results=results,error=error,query=query),400 if error else 200
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
