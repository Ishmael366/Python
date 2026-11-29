import os,secrets,sqlite3,time
from pathlib import Path
from contextlib import contextmanager
from urllib.parse import urlsplit
from flask import Flask,render_template,request,redirect,url_for,abort,flash,send_from_directory
from flask_login import LoginManager,UserMixin,login_user,logout_user,login_required,current_user
from flask_wtf import FlaskForm,CSRFProtect
from flask_bootstrap import Bootstrap5
from wtforms import StringField,PasswordField,TextAreaField,SubmitField
from wtforms.validators import DataRequired,Email,Length,Regexp
from werkzeug.security import generate_password_hash,check_password_hash
class RegisterForm(FlaskForm):
 name=StringField('Name',validators=[DataRequired(),Length(max=80),Regexp(r'^[^\r\n]+$')]);email=StringField('Email',validators=[DataRequired(),Email(),Length(max=254)]);password=PasswordField('Password',validators=[DataRequired(),Length(min=8,max=128)]);submit=SubmitField('Create account')
class LoginForm(FlaskForm):
 email=StringField('Email',validators=[DataRequired(),Email(),Length(max=254)]);password=PasswordField('Password',validators=[DataRequired(),Length(max=128)]);submit=SubmitField('Sign in')
class PostForm(FlaskForm):
 title=StringField('Title',validators=[DataRequired(),Length(max=160)]);body=TextAreaField('Story',validators=[DataRequired(),Length(max=20000)]);submit=SubmitField('Save story')
class CommentForm(FlaskForm):
 body=TextAreaField('Comment',validators=[DataRequired(),Length(max=2000)]);submit=SubmitField('Post comment')
class ActionForm(FlaskForm):pass
class User(UserMixin):
 def __init__(self,row,admin_email):self.id=str(row['id']);self.name=row['name'];self.email=row['email'];self.is_admin=self.email==admin_email

def create_app(config=None):
 app=Flask(__name__);app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),DATABASE=str(Path(__file__).with_name('members.sqlite3')),ADMIN_EMAIL=os.environ.get('ADMIN_EMAIL','').strip().lower(),SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',MAX_CONTENT_LENGTH=65536)
 if config:app.config.update(config)
 CSRFProtect(app);Bootstrap5(app);manager=LoginManager(app);manager.login_view='login';attempts={}
 @contextmanager
 def db():
  conn=sqlite3.connect(app.config['DATABASE']);conn.row_factory=sqlite3.Row;conn.execute('PRAGMA foreign_keys=ON')
  try:
   with conn:yield conn
  finally:conn.close()
 with db() as c:c.executescript('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT NOT NULL,email TEXT UNIQUE NOT NULL,password_hash TEXT NOT NULL);CREATE TABLE IF NOT EXISTS posts(id INTEGER PRIMARY KEY,title TEXT NOT NULL,body TEXT NOT NULL,author_id INTEGER NOT NULL REFERENCES users(id),created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);CREATE TABLE IF NOT EXISTS comments(id INTEGER PRIMARY KEY,body TEXT NOT NULL,author_id INTEGER NOT NULL REFERENCES users(id),post_id INTEGER NOT NULL REFERENCES posts(id) ON DELETE CASCADE,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);')
 @manager.user_loader
 def load_user(user_id):
  with db() as c:row=c.execute('SELECT id,name,email FROM users WHERE id=?',(user_id,)).fetchone()
  return User(row,app.config['ADMIN_EMAIL']) if row else None
 @app.context_processor
 def forms():return {'action_form':ActionForm()}
 @app.get('/')
 def index():
  with db() as c:posts=c.execute('SELECT p.*,u.name FROM posts p JOIN users u ON p.author_id=u.id ORDER BY p.id DESC').fetchall()
  return render_template('journal.html',title='Commonplace',posts=posts)
 @app.route('/register',methods=['GET','POST'])
 def register():
  form=RegisterForm()
  if form.validate_on_submit():
   try:
    with db() as c:row_id=c.execute('INSERT INTO users(name,email,password_hash) VALUES (?,?,?)',(form.name.data.strip(),form.email.data.strip().lower(),generate_password_hash(form.password.data))).lastrowid
   except sqlite3.IntegrityError:form.email.errors.append('An account with this email already exists.')
   else:
    from flask import session
    session.clear();login_user(load_user(str(row_id)));return redirect(url_for('index'))
  return render_template('form.html',title='Create an account',form=form)
 @app.route('/login',methods=['GET','POST'])
 def login():
  form=LoginForm();key=request.remote_addr or 'local';now=time.monotonic();failures=[t for t in attempts.get(key,[]) if now-t<600];attempts[key]=failures
  if request.method=='POST' and len(failures)>=5:return 'Too many unsuccessful sign-in attempts. Try again later.',429
  if form.validate_on_submit():
   with db() as c:row=c.execute('SELECT * FROM users WHERE email=?',(form.email.data.strip().lower(),)).fetchone()
   valid=check_password_hash(row['password_hash'],form.password.data) if row else False
   if valid:
    from flask import session
    session.clear();login_user(User(row,app.config['ADMIN_EMAIL']));attempts.pop(key,None);next_url=request.args.get('next','')
    if next_url.startswith('/') and not next_url.startswith('//') and '\\' not in next_url and not urlsplit(next_url).netloc:return redirect(next_url)
    return redirect(url_for('index'))
   failures.append(now);form.password.errors.append('Email or password is incorrect.')
  return render_template('form.html',title='Sign in',form=form)
 @app.post('/logout')
 @login_required
 def logout():logout_user();return redirect(url_for('index'))
 def admin():
  if not current_user.is_authenticated:abort(401)
  if not current_user.is_admin:abort(403)
 @app.route('/write',methods=['GET','POST'])
 @app.route('/posts/<int:post_id>/edit',methods=['GET','POST'])
 @login_required
 def edit(post_id=None):
  admin();row=None
  if post_id is not None:
   with db() as c:row=c.execute('SELECT * FROM posts WHERE id=?',(post_id,)).fetchone()
   if not row:abort(404)
  form=PostForm(data=dict(row) if row and request.method=='GET' else None)
  if form.validate_on_submit():
   with db() as c:
    if row:c.execute('UPDATE posts SET title=?,body=? WHERE id=?',(form.title.data.strip(),form.body.data.strip(),post_id))
    else:c.execute('INSERT INTO posts(title,body,author_id) VALUES (?,?,?)',(form.title.data.strip(),form.body.data.strip(),current_user.id))
   return redirect(url_for('index'))
  return render_template('form.html',title='Edit story' if row else 'Write a story',form=form)
 @app.route('/posts/<int:post_id>',methods=['GET','POST'])
 def post(post_id):
  with db() as c:row=c.execute('SELECT p.*,u.name FROM posts p JOIN users u ON p.author_id=u.id WHERE p.id=?',(post_id,)).fetchone()
  if not row:abort(404)
  form=CommentForm()
  if form.validate_on_submit():
   if not current_user.is_authenticated:return redirect(url_for('login',next=url_for('post',post_id=post_id)))
   with db() as c:c.execute('INSERT INTO comments(body,author_id,post_id) VALUES (?,?,?)',(form.body.data.strip(),current_user.id,post_id))
   return redirect(url_for('post',post_id=post_id))
  with db() as c:comments=c.execute('SELECT c.*,u.name FROM comments c JOIN users u ON c.author_id=u.id WHERE post_id=? ORDER BY c.id',(post_id,)).fetchall()
  return render_template('post.html',title=row['title'],post=row,comments=comments,form=form)
 @app.post('/posts/<int:post_id>/delete')
 @login_required
 def remove(post_id):
  admin()
  with db() as c:
   if not c.execute('DELETE FROM posts WHERE id=?',(post_id,)).rowcount:abort(404)
  return redirect(url_for('index'))
 @app.get('/download')
 @login_required
 def download():return send_from_directory(Path(__file__).parent/'protected','welcome.txt',as_attachment=True)
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
