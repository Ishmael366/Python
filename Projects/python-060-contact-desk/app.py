import os,secrets,time
from email.utils import parseaddr
from flask import Flask,request,session,render_template_string
from mailer import send_mail,valid_email

def create_app(config=None):
 app=Flask(__name__);app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),MAX_CONTENT_LENGTH=16384,SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',CONTACT_TO=os.environ.get('CONTACT_TO'),MAIL_ENABLED=False)
 if config:app.config.update(config)
 attempts={}
 @app.route('/',methods=['GET','POST'])
 def index():
  session.setdefault('csrf',secrets.token_hex(24));error='';success=''
  if request.method=='POST':
   if not secrets.compare_digest(session['csrf'],request.form.get('csrf','')):return 'Invalid form token',400
   now=time.monotonic();key=request.remote_addr;recent=[t for t in attempts.get(key,[]) if now-t<600];attempts[key]=recent
   if len(recent)>=5:return 'Please wait before sending again.',429
   recent.append(now)
   try:
    name=request.form.get('name','').strip();email=valid_email(request.form.get('email','').strip());body=request.form.get('message','').strip()
    if not 1<=len(name)<=100 or any(c in name for c in '\r\n') or not 10<=len(body)<=5000:raise ValueError('Use a name up to 100 characters and a message of 10–5000 characters')
    if not app.config['MAIL_ENABLED'] or not app.config['CONTACT_TO']:raise ValueError('Email delivery is not configured. Your message has not been sent.')
    app.config.get('DELIVER',send_mail)(app.config['CONTACT_TO'],'Contact request',f'From: {name} <{email}>\n\n{body}',send=True);success='Your message was sent.'
   except ValueError as e:error=str(e)
   except Exception:error='Delivery failed. Your message was not confirmed; please try again later.'
  return render_template_string(TEMPLATE,error=error,success=success),400 if error else 200
 return app
TEMPLATE='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Contact Desk</title><style>body{max-width:720px;margin:60px auto;padding:24px;background:#f4f0e8;color:#243a35;font:18px/1.6 system-ui}h1{font-size:52px}form{padding:28px;background:white;border-radius:18px}label{display:block;margin:16px 0}input,textarea,button{font:inherit;width:100%;box-sizing:border-box;padding:12px;border:1px solid #acbdb3;border-radius:8px}button{background:#275b47;color:white}</style><h1>Let\'s talk.</h1><p>A place for questions, collaboration and thoughtful feedback.</p>{% if error %}<p role="alert">{{error}}</p>{% endif %}{% if success %}<p role="status">{{success}}</p>{% endif %}<form method="post"><input type="hidden" name="csrf" value="{{session.csrf}}"><label>Name<input name="name" required maxlength="100"></label><label>Email<input type="email" name="email" required maxlength="254"></label><label>Message<textarea name="message" rows="6" minlength="10" maxlength="5000" required></textarea></label><button>Send message</button></form></html>'
if __name__=='__main__':
 app=create_app({'MAIL_ENABLED':os.environ.get('MAIL_ENABLED')=='1'});app.run(host='127.0.0.1',debug=False)
