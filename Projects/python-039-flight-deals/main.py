import argparse,json,re
from datetime import date
from decimal import Decimal
from api import request,required,sheet_url,sheet_headers,sms

def airport(code):
 code=code.upper()
 if not re.fullmatch(r'[A-Z]{3}',code):raise ValueError('Airport codes need three letters')
 return code
def cheapest(payload):
 choices=[]
 for item in payload.get('best_flights',[])+payload.get('other_flights',[]):
  price=item.get('price');legs=item.get('flights',[])
  if type(price) not in (int,float) or price<0 or not legs:continue
  choices.append({'price':price,'departure':legs[0]['departure_airport']['id'],'destination':legs[-1]['arrival_airport']['id'],'departure_time':legs[0]['departure_airport'].get('time'),'stops':len(legs)-1,'duration':item.get('total_duration')})
 return min(choices,key=lambda x:x['price']) if choices else None
def search(origin,destination,outbound,call=request):
 date.fromisoformat(outbound);params={'engine':'google_flights','departure_id':airport(origin),'arrival_id':airport(destination),'outbound_date':outbound,'type':2,'currency':'USD','api_key':required('SERPAPI_KEY'),'stops':1}
 result=cheapest(call('GET','https://serpapi.com/search.json',params=params))
 if result is None:params.pop('stops');result=cheapest(call('GET','https://serpapi.com/search.json',params=params))
 return result
def check_sheet(origin,outbound,send=False,call=request):
 data=call('GET',sheet_url('SHEETY_PRICES_URL'),headers=sheet_headers());rows=data.get('prices')
 if not isinstance(rows,list):raise ValueError('Expected a prices sheet with iataCode and lowestPrice columns')
 deals=[]
 for row in rows:
  offer=search(origin,row['iataCode'],outbound,call)
  if offer and Decimal(str(offer['price']))<Decimal(str(row['lowestPrice'])):
   offer['city']=row.get('city',offer['destination']);offer['currency']='USD';offer['message_sent']=False
   if send:sms(f"Flight deal: {offer['departure']} to {offer['destination']} for USD {offer['price']} on {outbound}. {offer['stops']} stop(s). Verify fares before booking.",call);offer['message_sent']=True
   deals.append(offer)
 return deals
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('origin');p.add_argument('date');p.add_argument('--send',action='store_true');a=p.parse_args()
 try:print(json.dumps(check_sheet(a.origin,a.date,a.send),indent=2))
 except (ValueError,RuntimeError,KeyError) as e:p.exit(1,str(e)+'\n')
