import argparse,json,os,smtplib,ssl
from email.message import EmailMessage
from email.utils import parseaddr
from api import request,required,sheet_url,sheet_headers
from flights import check_sheet

def subscribers(payload):
 rows=payload.get('users')
 if not isinstance(rows,list):raise ValueError('Expected a users sheet')
 result=[];seen=set()
 for row in rows:
  email=str(row.get('email','')).strip()
  if '@' not in email or '\r' in email or '\n' in email or parseaddr(email)[1]!=email:raise ValueError('Invalid subscriber email')
  if email.casefold() not in seen:result.append(email);seen.add(email.casefold())
 return result
def messages(deals,emails,sender):
 result=[]
 for email in emails:
  msg=EmailMessage();msg['To']=email;msg['From']=sender;msg['Subject']='Flight deals from your watch list';msg.set_content('\n'.join(f"{d['departure']} → {d['destination']}: USD {d['price']}, {d['stops']} stop(s), departure {d.get('departure_time') or 'check provider'}." for d in deals)+'\n\nPrices can change. Verify details with the provider before booking.');result.append(msg)
 return result
def run(origin,outbound,send=False,call=request,smtp_factory=smtplib.SMTP_SSL):
 deals=check_sheet(origin,outbound,False,call)
 if not deals:return {'deals':[],'recipients':0,'sent':0}
 emails=subscribers(call('GET',sheet_url('SHEETY_USERS_URL'),headers=sheet_headers()));msgs=messages(deals,emails,os.environ.get('SMTP_FROM','preview@example.com'));result={'deals':deals,'recipients':len(emails),'sent':0}
 if send:
  host=required('SMTP_HOST');port=int(os.environ.get('SMTP_PORT','465'));user=required('SMTP_USER');password=required('SMTP_PASSWORD');sender=required('SMTP_FROM');msgs=messages(deals,emails,sender)
  with smtp_factory(host,port,context=ssl.create_default_context(),timeout=20) as server:
   server.login(user,password)
   for msg in msgs:server.send_message(msg);result['sent']+=1
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('origin');p.add_argument('date');p.add_argument('--send',action='store_true');a=p.parse_args()
 try:print(json.dumps(run(a.origin,a.date,a.send),indent=2))
 except (ValueError,RuntimeError,OSError,KeyError) as e:p.exit(1,str(e)+'\n')
