import os,secrets,sqlite3
from pathlib import Path
from contextlib import contextmanager
from flask import Flask,render_template,request,session,redirect,url_for,abort

def create_app(test_config=None):
 app=Flask(__name__);app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),DATABASE=str(Path(__file__).with_name('journal.sqlite3')),SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',MAX_CONTENT_LENGTH=32768)
 if test_config:app.config.update(test_config)
 @contextmanager
 def db():
  conn=sqlite3.connect(app.config['DATABASE']);conn.row_factory=sqlite3.Row
  try:
   with conn:yield conn
  finally:conn.close()
 with db() as c:c.execute('CREATE TABLE IF NOT EXISTS posts(id INTEGER PRIMARY KEY,title TEXT NOT NULL,body TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)')
 @app.before_request
 def csrf():
  if 'csrf' not in session:session['csrf']=secrets.token_hex(24)
  if request.method=='POST' and not secrets.compare_digest(session['csrf'],request.form.get('csrf','')):abort(400)
 @app.get('/')
 def index():
  with db() as c:posts=c.execute('SELECT * FROM posts ORDER BY id DESC').fetchall()
  return render_template('journal.html',title='Open Journal',posts=posts,editing=None,error='')
 @app.route('/write',methods=['GET','POST'])
 @app.route('/posts/<int:post_id>/edit',methods=['GET','POST'])
 def write(post_id=None):
  current=None
  if post_id is not None:
   with db() as c:current=c.execute('SELECT * FROM posts WHERE id=?',(post_id,)).fetchone()
   if current is None:abort(404)
  error=''
  if request.method=='POST':
   title=request.form.get('title','').strip();body=request.form.get('body','').strip()
   if not title or len(title)>100 or not body or len(body)>10000:error='Add a title up to 100 characters and a story up to 10,000 characters.'
   else:
    with db() as c:
     if post_id is None:c.execute('INSERT INTO posts(title,body) VALUES (?,?)',(title,body))
     else:c.execute('UPDATE posts SET title=?,body=? WHERE id=?',(title,body,post_id))
    return redirect(url_for('index'))
   current={'id':post_id,'title':title,'body':body}
  return render_template('write.html',title='Write a note',editing=current,error=error),400 if error else 200
 @app.post('/posts/<int:post_id>/delete')
 def delete(post_id):
  with db() as c:
   changed=c.execute('DELETE FROM posts WHERE id=?',(post_id,)).rowcount
   if not changed:abort(404)
  return redirect(url_for('index'))
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
