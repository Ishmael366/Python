import argparse,json
from decimal import Decimal,InvalidOperation
from api import request,required,sms

def movement(data):
 rows=data.get('Time Series (Daily)',{});days=sorted(rows,reverse=True)
 if len(days)<2:raise ValueError('Two daily closes are required; check API limits and symbol')
 latest,previous=(Decimal(rows[d]['4. close']) for d in days[:2])
 if not latest.is_finite() or not previous.is_finite() or latest<=0 or previous<=0:raise ValueError('Invalid closing price')
 return {'date':days[0],'previous_date':days[1],'close':str(latest),'previous_close':str(previous),'percent':(latest-previous)/previous*100}
def run(symbol,company,threshold=5,send=False,call=request):
 if not symbol.strip() or not company.strip() or not 0<threshold<=100:raise ValueError('Provide symbol, company and a positive percentage threshold')
 result=movement(call('GET','https://www.alphavantage.co/query',params={'function':'TIME_SERIES_DAILY','symbol':symbol,'apikey':required('ALPHAVANTAGE_API_KEY')}));change=result.pop('percent');result['percent_change']=str(change.quantize(Decimal('.01')));result['articles']=[];result['message_sent']=False
 if abs(change)>=Decimal(str(threshold)):
  data=call('GET','https://newsapi.org/v2/everything',params={'q':company,'sortBy':'publishedAt','pageSize':3,'language':'en'},headers={'X-Api-Key':required('NEWS_API_KEY')})
  if data.get('status')!='ok':raise ValueError('News service did not return usable results')
  result['articles']=[{'title':a.get('title',''),'url':a.get('url','')} for a in data.get('articles',[])[:3]]
  if send:
   text=f"{symbol}: {result['percent_change']}% on {result['date']}. "+' '.join(a['title']+' '+a['url'] for a in result['articles']);result['message_id']=sms(text[:1400],call).get('sid');result['message_sent']=True
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('symbol');p.add_argument('company');p.add_argument('--threshold',type=float,default=5);p.add_argument('--send',action='store_true');a=p.parse_args()
 try:print(json.dumps(run(a.symbol,a.company,a.threshold,a.send),indent=2))
 except (ValueError,RuntimeError,KeyError,InvalidOperation) as e:p.exit(1,str(e)+'\n')
