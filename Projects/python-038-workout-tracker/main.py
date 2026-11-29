import argparse,json
from datetime import datetime
from api import request,required,sheet_url,sheet_headers

def workout_rows(payload,now=None):
 now=now or datetime.now();rows=[]
 for exercise in payload.get('exercises',[]):
  minutes=float(exercise['duration_min']);calories=float(exercise['nf_calories'])
  import math
  if not math.isfinite(minutes) or not math.isfinite(calories) or minutes<=0 or calories<0:raise ValueError('Invalid exercise result')
  rows.append({'date':now.strftime('%d/%m/%Y'),'time':now.strftime('%H:%M:%S'),'exercise':str(exercise['name']).title(),'duration':minutes,'calories':calories})
 if not rows:raise ValueError('The exercise service returned no activities')
 return rows
def run(query,write=False,call=request):
 if not query.strip() or len(query)>1000:raise ValueError('Provide a short exercise description')
 data=call('POST','https://trackapi.nutritionix.com/v2/natural/exercise',data={'query':query},headers={'x-app-id':required('NUTRITIONIX_APP_ID'),'x-app-key':required('NUTRITIONIX_API_KEY')});rows=workout_rows(data)
 if write:
  url=sheet_url();headers=sheet_headers()
  for row in rows:call('POST',url,data={'workout':row},headers=headers)
 return {'workouts':rows,'written':write}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('query');p.add_argument('--write',action='store_true');a=p.parse_args()
 try:print(json.dumps(run(a.query,a.write),indent=2))
 except (ValueError,RuntimeError,KeyError) as e:p.exit(1,str(e)+'\n')
