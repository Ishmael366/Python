import argparse,json,re
from datetime import datetime
from decimal import Decimal
from api import request,required

def pixel_url(username,graph,date=None):
 if not re.fullmatch(r'[a-z0-9-]{1,32}',username) or not re.fullmatch(r'[a-z][a-z0-9-]{0,31}',graph):raise ValueError('Use a valid username and graph ID')
 base=f'https://pixe.la/v1/users/{username}/graphs/{graph}'
 if date:
  if not re.fullmatch(r'\d{8}',date):raise ValueError('Use YYYYMMDD')
  datetime.strptime(date,'%Y%m%d');base+='/'+date
 return base
def mutate(action,username,graph,date,quantity=None,write=False,call=request):
 datetime.strptime(date,'%Y%m%d');headers={};base=pixel_url(username,graph);data=None
 if action in ('add','update'):
  value=Decimal(str(quantity))
  if not value.is_finite() or value<0:raise ValueError('Quantity must be nonnegative')
  data={'date':date,'quantity':str(value)} if action=='add' else {'quantity':str(value)}
 method={'add':'POST','update':'PUT','delete':'DELETE'}[action];url=base if action=='add' else pixel_url(username,graph,date)
 if not write:return {'action':action,'date':date,'quantity':data.get('quantity') if data else None,'written':False}
 headers={'X-USER-TOKEN':required('PIXELA_TOKEN')};result=call(method,url,data=data,headers=headers)
 if result.get('isSuccess') is not True:raise ValueError('Habit service rejected the operation')
 return {'written':True,'action':action,'date':date}
def create_graph(username,graph,name,unit='minutes',color='shibafu',write=False,call=request):
 base=pixel_url(username,graph).rsplit('/',1)[0]
 if not name.strip() or len(name)>100 or not unit.strip() or len(unit)>32 or color not in {'shibafu','momiji','sora','ichou','ajisai','kuro'}:raise ValueError('Invalid graph settings')
 data={'id':graph,'name':name.strip(),'unit':unit.strip(),'type':'float','color':color}
 if not write:return {'graph':data,'written':False}
 result=call('POST',base,data=data,headers={'X-USER-TOKEN':required('PIXELA_TOKEN')})
 if result.get('isSuccess') is not True:raise ValueError('Habit service rejected graph creation')
 return {'graph':graph,'written':True}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('action',choices=['add','update','delete','create-graph']);p.add_argument('username');p.add_argument('graph');p.add_argument('date',nargs='?',default=datetime.now().strftime('%Y%m%d'));p.add_argument('--name');p.add_argument('--unit',default='minutes');p.add_argument('--quantity');p.add_argument('--write',action='store_true');a=p.parse_args()
 try:print(json.dumps(create_graph(a.username,a.graph,a.name or a.graph,a.unit,write=a.write) if a.action=='create-graph' else mutate(a.action,a.username,a.graph,a.date,a.quantity,a.write),indent=2))
 except (ValueError,RuntimeError) as e:p.exit(1,str(e)+'\n')
