from math import radians,sin,cos,asin,sqrt
from datetime import datetime,timezone
from urllib.request import urlopen
from urllib.parse import urlencode
import json

def distance_km(lat,lon,other_lat,other_lon):
 if not all(-90<=v<=90 for v in [lat,other_lat]) or not all(-180<=v<=180 for v in [lon,other_lon]):raise ValueError('Invalid coordinates')
 a,b,da,dl=map(radians,[lat,other_lat,other_lat-lat,other_lon-lon]);h=sin(da/2)**2+cos(a)*cos(b)*sin(dl/2)**2;return 6371*2*asin(min(1,sqrt(h)))
def dark(sunrise,sunset,now):
 rise=datetime.fromisoformat(sunrise.replace('Z','+00:00'));setting=datetime.fromisoformat(sunset.replace('Z','+00:00'))
 if any(t.tzinfo is None for t in [rise,setting,now]):raise ValueError('Use timezone-aware times')
 return not rise<=now<setting

def fetch_json(url):
 with urlopen(url,timeout=15) as response:return json.load(response)
def observe(lat,lon,threshold=500,fetch=fetch_json,now=None):
 now=now or datetime.now(timezone.utc);station=fetch('https://api.wheretheiss.at/v1/satellites/25544');sun=fetch('https://api.sunrise-sunset.org/json?'+urlencode({'lat':lat,'lng':lon,'date':now.date().isoformat(),'formatted':0}))
 if sun.get('status')!='OK':raise ValueError('Sunrise service did not return a usable result')
 if not sun['results'].get('sunrise') or not sun['results'].get('sunset'):raise ValueError('Polar-day or polar-night data requires a separate visibility calculation')
 distance=distance_km(lat,lon,float(station['latitude']),float(station['longitude']));night=dark(sun['results']['sunrise'],sun['results']['sunset'],now)
 return {'station_distance_km':round(distance,1),'within_distance_threshold':distance<=threshold,'observer_in_darkness':night,'possible_overhead_opportunity':distance<=threshold and night,'note':'A proximity and darkness estimate, not a guaranteed visible pass. No messages sent.','sunrise_data':'https://sunrise-sunset.org','station_data':'https://wheretheiss.at'}
