import os,smtplib,ssl
from email.message import EmailMessage
from email.utils import parseaddr

def valid_email(value):
 if not value or '\r' in value or '\n' in value or parseaddr(value)[1]!=value or '@' not in value:raise ValueError('Use a plain email address')
 return value

def send_mail(to,subject,body,send=False,smtp=smtplib.SMTP):
 msg=EmailMessage();msg['From']=valid_email(os.environ.get('SMTP_FROM','preview@example.com'));msg['To']=valid_email(to);msg['Subject']=subject;msg.set_content(body)
 if not send:return msg
 host=os.environ['SMTP_HOST'];user=os.environ['SMTP_USER'];password=os.environ['SMTP_PASSWORD'];port=int(os.environ.get('SMTP_PORT','587'))
 with smtp(host,port,timeout=20) as connection:
  connection.ehlo();connection.starttls(context=ssl.create_default_context());connection.ehlo();connection.login(user,password);connection.send_message(msg)
 return msg
