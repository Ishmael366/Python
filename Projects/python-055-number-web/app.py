import os,secrets,random
from flask import Flask,render_template,request,session,redirect,url_for

def create_app(test_config=None):
 app=Flask(__name__);app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax')
 if test_config:app.config.update(test_config)
 @app.route('/',methods=['GET','POST'])
 def game():
  if 'number' not in session:session.update(number=random.randint(1,100),attempts=0,won=False,csrf=secrets.token_hex(24))
  result='Find the secret number from 1 to 100.';error=''
  if request.method=='POST':
   if not secrets.compare_digest(request.form.get('csrf',''),session['csrf']):return 'Invalid form token',400
   if request.form.get('action')=='restart':session.clear();return redirect(url_for('game'))
   try:
    value=int(request.form.get('guess',''));assert 1<=value<=100
    if session['won']:result='You already found it. Start a new round.'
    else:
     session['attempts']+=1
     if value==session['number']:session['won']=True;result='You found it!'
     elif value<session['number']:result='Go higher.'
     else:result='Go lower.'
   except (ValueError,AssertionError):error='Enter a whole number from 1 to 100.'
  return render_template('game.html',title='Guesswork',result=result,error=error)
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
