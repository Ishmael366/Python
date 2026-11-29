import os,secrets,sqlite3,time
from pathlib import Path
from contextlib import contextmanager
from flask import Flask,render_template,request,session,redirect,abort,url_for
from werkzeug.security import generate_password_hash,check_password_hash
SCHEMA="""PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,email TEXT NOT NULL UNIQUE,password_hash TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY,name TEXT NOT NULL,description TEXT NOT NULL,price_cents INTEGER NOT NULL CHECK(price_cents>0),stock INTEGER NOT NULL CHECK(stock>=0),active INTEGER NOT NULL DEFAULT 1);
CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY,user_id INTEGER NOT NULL REFERENCES users(id),total_cents INTEGER NOT NULL,status TEXT NOT NULL DEFAULT 'Awaiting collection payment',created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS order_lines(id INTEGER PRIMARY KEY,order_id INTEGER NOT NULL REFERENCES orders(id),product_id INTEGER NOT NULL REFERENCES products(id),name TEXT NOT NULL,unit_cents INTEGER NOT NULL,quantity INTEGER NOT NULL CHECK(quantity>0));"""
def create_app(config=None):
 app=Flask(__name__);app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),DATABASE=str(Path(__file__).with_name('shop.sqlite3')),ADMIN_EMAIL=os.environ.get('ADMIN_EMAIL','').lower(),MAX_CONTENT_LENGTH=32768,SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax')
 if config:app.config.update(config)
 @contextmanager
 def db():
  c=sqlite3.connect(app.config['DATABASE'],timeout=10);c.row_factory=sqlite3.Row;c.execute('PRAGMA foreign_keys=ON')
  try:
   with c:yield c
  finally:c.close()
 app.extensions['db']=db
 with db() as c:
  c.executescript(SCHEMA)
  if c.execute('SELECT COUNT(*) FROM products').fetchone()[0]==0:c.executemany('INSERT INTO products(name,description,price_cents,stock) VALUES(?,?,?,?)',[('Field notebook','A pocket journal for sketches, plans and everyday observations.',1200,25),('Studio mug','A generous ceramic cup for a slow morning at your desk.',1800,15),('Canvas tote','A reusable everyday carry for books, tools and small discoveries.',2200,20)])
 def user():
  with db() as c:return c.execute('SELECT id,email FROM users WHERE id=?',(session.get('user_id'),)).fetchone()
 def administrator():
  person=user()
  if not person or not app.config['ADMIN_EMAIL'] or person['email']!=app.config['ADMIN_EMAIL']:abort(403)
 @app.before_request
 def prepare():
  session.setdefault('csrf',secrets.token_hex(24));session.setdefault('cart',{})
  if request.method=='POST' and not secrets.compare_digest(session['csrf'],request.form.get('csrf','')):abort(400)
 @app.context_processor
 def context():return {'person':user(),'csrf':session['csrf'],'cart_count':sum(session['cart'].values()),'money':lambda cents:f'${cents/100:.2f}'}
 @app.get('/')
 def index():
  with db() as c:products=c.execute('SELECT * FROM products WHERE active=1 ORDER BY id').fetchall()
  return render_template('catalog.html',products=products)
 @app.route('/account/<mode>',methods=['GET','POST'])
 def account(mode):
  if mode not in {'login','register'}:abort(404)
  error=''
  if request.method=='POST':
   email=request.form.get('email','').strip().lower();password=request.form.get('password','')
   import re
   if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email) or len(email)>254 or not 12<=len(password)<=128:error='Use a valid email and password of 12–128 characters.'
   else:
    with db() as c:
     person=c.execute('SELECT * FROM users WHERE email=?',(email,)).fetchone()
     if mode=='register':
      if person:error='Account unavailable. Try signing in.'
      else:
       result=c.execute('INSERT INTO users(email,password_hash) VALUES(?,?)',(email,generate_password_hash(password)));person={'id':result.lastrowid}
     elif not person or not check_password_hash(person['password_hash'],password):error='Sign-in failed.'
    if not error:
     cart=session.get('cart',{});session.clear();session['user_id']=person['id'];session['cart']=cart;return redirect(url_for('cart'))
  return render_template('account.html',mode=mode,error=error),400 if error else 200
 @app.post('/logout')
 def logout():session.clear();return redirect('/')
 @app.post('/cart/<int:ident>')
 def add(ident):
  try:quantity=int(request.form.get('quantity','1'))
  except ValueError:abort(400)
  with db() as c:product=c.execute('SELECT * FROM products WHERE id=? AND active=1',(ident,)).fetchone()
  if not product:abort(404)
  if not 0<=quantity<=min(product['stock'],99):abort(400)
  items=dict(session['cart'])
  if quantity:items[str(ident)]=quantity
  else:items.pop(str(ident),None)
  session['cart']=items;return redirect(url_for('cart'))
 def lines(c):
  result=[]
  for ident,quantity in session['cart'].items():
   item=c.execute('SELECT * FROM products WHERE id=? AND active=1',(ident,)).fetchone()
   if not item or item['stock']<quantity:raise ValueError('A product is no longer available in the requested quantity. Update your cart.')
   result.append({'product':dict(item),'quantity':quantity,'subtotal':item['price_cents']*quantity})
  return result
 @app.get('/cart')
 def cart():
  error=''
  with db() as c:
   try:items=lines(c)
   except ValueError as e:error=str(e);items=[]
  return render_template('cart.html',items=items,total=sum(x['subtotal'] for x in items),error=error)
 @app.post('/checkout')
 def checkout():
  person=user()
  if not person:return redirect(url_for('account',mode='login'))
  with db() as c:
   c.execute('BEGIN IMMEDIATE')
   try:
    items=lines(c)
    if not items:raise ValueError('Your cart is empty.')
    total=sum(x['subtotal'] for x in items);order=c.execute('INSERT INTO orders(user_id,total_cents) VALUES(?,?)',(person['id'],total)).lastrowid
    for line in items:
     item=line['product'];quantity=line['quantity'];result=c.execute('UPDATE products SET stock=stock-? WHERE id=? AND stock>=?',(quantity,item['id'],quantity))
     if not result.rowcount:raise ValueError('Stock changed. Please review your cart.')
     c.execute('INSERT INTO order_lines(order_id,product_id,name,unit_cents,quantity) VALUES(?,?,?,?,?)',(order,item['id'],item['name'],item['price_cents'],quantity))
   except ValueError as e:c.rollback();return render_template('message.html',title='Review your order',message=str(e)),409
  session['cart']={};return redirect(url_for('order_page',ident=order))
 @app.get('/orders/<int:ident>')
 def order_page(ident):
  person=user()
  if not person:abort(401)
  with db() as c:
   order=c.execute('SELECT * FROM orders WHERE id=? AND user_id=?',(ident,person['id'])).fetchone();items=c.execute('SELECT * FROM order_lines WHERE order_id=?',(ident,)).fetchall()
  if not order:abort(404)
  return render_template('order.html',order=order,items=items)
 @app.route('/admin/products',methods=['GET','POST'])
 def admin():
  administrator();error=''
  if request.method=='POST':
   try:
    ident=int(request.form['id']);stock=int(request.form['stock']);price=int(request.form['price_cents']);name=request.form['name'].strip();description=request.form['description'].strip()
    if not 0<=stock<=100000 or not 0<price<=10000000 or not 1<=len(name)<=120 or not 1<=len(description)<=3000:raise ValueError('Invalid product fields')
    with db() as c:
     if not c.execute('UPDATE products SET name=?,description=?,stock=?,price_cents=? WHERE id=?',(name,description,stock,price,ident)).rowcount:abort(404)
   except (ValueError,KeyError):error='Invalid product fields.'
  with db() as c:products=c.execute('SELECT * FROM products ORDER BY id').fetchall()
  return render_template('admin.html',products=products,error=error),400 if error else 200
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
