import os,secrets
from contextlib import contextmanager
from pathlib import Path
from flask import Flask,render_template,request,session,redirect,url_for,abort,jsonify
from sqlalchemy import create_engine,MetaData,Table,Column,Integer,Float,String,Text,select,insert,update,delete
CONFIG={'title': 'Cafe Compass', 'tagline': 'Find a place to focus.', 'item': 'Cafe', 'fields': [('name', 'Cafe name', 'text', 120), ('location', 'Location', 'text', 200), ('wifi', 'Wi-Fi quality', 'number', 5), ('power', 'Power sockets', 'number', 5), ('coffee', 'Coffee quality', 'number', 5)], 'order': 'name', 'descending': False}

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
 @app.route('/add',methods=['GET','POST'])
 def add_form():
  from forms import CafeForm
  form=CafeForm();form.csrf.data=session['csrf']
  if form.validate_on_submit():
   values=validated({key:getattr(form,key).data for key in ('name','location','wifi','power','coffee')})
   with engine.begin() as c:c.execute(insert(items).values(**values))
   return redirect(url_for('index'))
  return render_template('wtform.html',cfg=CONFIG,form=form),400 if request.method=='POST' else 200
 @app.get('/export.csv')
 def export_csv():
  import io,csv
  from flask import Response
  buffer=io.StringIO();writer=csv.DictWriter(buffer,fieldnames=['name','location','wifi','power','coffee']);writer.writeheader()
  with engine.connect() as c:
   for row in c.execute(select(items)).mappings():writer.writerow({key:row[key] for key in writer.fieldnames})
  return Response(buffer.getvalue(),mimetype='text/csv',headers={'Content-Disposition':'attachment; filename=cafes.csv'})
 @app.post('/import-csv')
 def import_csv():
  import io,csv
  upload=request.files.get('csv')
  if not upload:abort(400)
  try:
   rows=list(csv.DictReader(io.StringIO(upload.read(32768).decode('utf-8-sig'))))
   if not rows or len(rows)>200:raise ValueError('Use 1–200 CSV rows')
   values=[validated(row) for row in rows]
  except (ValueError,UnicodeError,KeyError):abort(400)
  with engine.begin() as c:c.execute(insert(items),values)
  return redirect(url_for('index'))
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
