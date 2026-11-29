from flask import Flask,request,render_template_string
from urllib.parse import urlencode
from network import get_json

def forecast(city,fetch=get_json):
 city=city.strip()
 if not city or len(city)>100:raise ValueError('Enter a city up to 100 characters')
 locations=fetch('https://geocoding-api.open-meteo.com/v1/search?'+urlencode({'name':city,'count':1,'language':'en','format':'json'})).get('results',[])
 if not locations:raise ValueError('City not found')
 place=locations[0];data=fetch('https://api.open-meteo.com/v1/forecast?'+urlencode({'latitude':place['latitude'],'longitude':place['longitude'],'daily':'temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code','timezone':'auto','forecast_days':5}))
 daily=data['daily'];rows=[{key:daily[key][i] for key in daily} for i in range(len(daily['time']))];return {'place':place['name']+', '+place.get('country',''),'rows':rows}

def create_app(config=None):
 app=Flask(__name__);app.config.update(config or {})
 @app.get('/')
 def index():
  city=request.args.get('city','');result=None;error=''
  if city:
   try:result=forecast(city,app.config.get('FETCH',get_json))
   except ValueError as e:error=str(e)
   except Exception:error='Weather service unavailable. Please try again later.'
  return render_template_string(TEMPLATE,city=city,result=result,error=error),400 if error else 200
 return app
TEMPLATE='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Forecast Window</title><style>body{font:18px system-ui;background:#edf3f5;color:#172b40;max-width:960px;margin:auto;padding:48px 24px}form{display:flex;gap:12px}input,button{font:inherit;padding:12px;border:1px solid #adc3ce;border-radius:8px}button{background:#183f52;color:white}.days{display:grid;grid-template-columns:repeat(auto-fit,minmax(155px,1fr));gap:16px}article{background:white;padding:20px;border-radius:16px}footer{margin-top:40px;font-size:14px}</style><h1>Forecast Window</h1><p>Five days of weather, wherever you are heading.</p><form><label>City <input name="city" value="{{city}}" required maxlength="100"></label><button>View forecast</button></form>{% if error %}<p role="alert">{{error}}</p>{% endif %}{% if result %}<h2>{{result.place}}</h2><section class="days">{% for row in result.rows %}<article><h3>{{row.time}}</h3><p>{{row.temperature_2m_min}}–{{row.temperature_2m_max}} °C</p><p>Rain chance {{row.precipitation_probability_max}}%</p><p>WMO weather code {{row.weather_code}}</p></article>{% endfor %}</section>{% endif %}<footer>Data: <a href="https://open-meteo.com/">Open-Meteo</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Forecasts are estimates.</footer></html>'
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
