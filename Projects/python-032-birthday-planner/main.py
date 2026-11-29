import argparse,csv,calendar,json
from mailer import send_mail
from datetime import date
from email.message import EmailMessage
from email.utils import parseaddr

def due_birthdays(path,today):
 result=[]
 with open(path,newline='',encoding='utf-8-sig') as f:
  rows=csv.DictReader(f)
  if not {'name','email','month','day'}<=set(rows.fieldnames or []):raise ValueError('CSV needs name,email,month,day')
  for row in rows:
   month,day=int(row['month']),int(row['day']);date(2000,month,day)
   if '\n' in row['email'] or '\r' in row['email'] or parseaddr(row['email'])[1]!=row['email'] or '@' not in row['email']:raise ValueError('Invalid recipient email')
   if not row['name'].strip():raise ValueError('Missing name')
   observed=(month,day)
   if observed==(2,29) and not calendar.isleap(today.year):observed=(2,28)
   if observed==(today.month,today.day):result.append({'name':row['name'].strip(),'email':row['email']})
 return result

def message(person,sender):
 msg=EmailMessage();msg['From']=sender;msg['To']=person['email'];msg['Subject']='Happy birthday!'
 msg.set_content(f"Happy birthday, {person['name']}!\n\nWishing you a wonderful day and a happy year ahead.\n")
 return msg

def main():
 parser=argparse.ArgumentParser(description='Birthday messages: preview by default; explicit --send enables configured SMTP delivery.')
 parser.add_argument('--send',action='store_true');parser.add_argument('csv');parser.add_argument('--date',default=date.today().isoformat());parser.add_argument('--sender',default='learner@example.com');args=parser.parse_args()
 people=due_birthdays(args.csv,date.fromisoformat(args.date));print(f'{len(people)} birthday message(s) due. Prepared for delivery only when --send is present.')
 for person in people:
  if args.send:
   msg=message(person,args.sender);send_mail(person['email'],str(msg['Subject']),msg.get_content(),send=True)
  else:print(message(person,args.sender).as_string())
if __name__=='__main__':main()
