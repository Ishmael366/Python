import argparse,json,time
from api import request,required,sms

def precipitation(forecast,now=None):
 now=time.time() if now is None else now
 rows=forecast.get('list')
 if not isinstance(rows,list):raise ValueError('Weather response has no forecast list')
 return [x for x in rows if now<=float(x['dt'])<=now+12*3600 and any(200<=int(w['id'])<700 for w in x.get('weather',[]))]
def run(lat,lon,send=False,call=request,now=None):
 if not -90<=lat<=90 or not -180<=lon<=180:raise ValueError('Invalid coordinates')
 data=call('GET','https://api.openweathermap.org/data/2.5/forecast',params={'lat':lat,'lon':lon,'appid':required('OPENWEATHER_API_KEY'),'units':'metric'});rain=precipitation(data,now);result={'precipitation_expected':bool(rain),'forecast_times':[x['dt'] for x in rain],'message_sent':False}
 if rain and send:result['message_id']=sms('Rain or snow is forecast in the next 12 hours. Check local conditions before heading out.',call).get('sid');result['message_sent']=True
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--lat',type=float,required=True);p.add_argument('--lon',type=float,required=True);p.add_argument('--send',action='store_true',help='Send the configured Twilio SMS if precipitation is forecast');a=p.parse_args()
 try:print(json.dumps(run(a.lat,a.lon,a.send),indent=2))
 except (ValueError,RuntimeError,KeyError) as e:p.exit(1,str(e)+'\n')
