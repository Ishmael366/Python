import os,json,base64,math
from urllib.request import Request,build_opener,HTTPRedirectHandler
from urllib.parse import urlencode,urlparse
from urllib.error import HTTPError,URLError
class APIError(RuntimeError):pass
class NoRedirect(HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):raise APIError('API redirect refused')
def required(name):
 value=os.environ.get(name,'').strip()
 if not value:raise ValueError('Set '+name+' in your environment')
 return value
def request(method,url,*,params=None,data=None,form=None,headers=None):
 if urlparse(url).scheme!='https':raise ValueError('API requests require HTTPS')
 if params:url+=('&' if '?' in url else '?')+urlencode(params)
 headers=dict(headers or {});headers.setdefault('User-Agent','CourseProject/1.0')
 if data is not None:body=json.dumps(data,allow_nan=False).encode();headers['Content-Type']='application/json'
 elif form is not None:body=urlencode(form).encode();headers['Content-Type']='application/x-www-form-urlencoded'
 else:body=None
 try:
  with build_opener(NoRedirect).open(Request(url,data=body,headers=headers,method=method),timeout=20) as response:
   raw=response.read(5_000_001)
   if len(raw)>5_000_000:raise APIError('API response too large')
   return json.loads(raw) if raw else {}
 except HTTPError as e:raise APIError('API request failed: HTTP '+str(e.code)) from None
 except (URLError,TimeoutError):raise APIError('API connection failed') from None
 except json.JSONDecodeError:raise APIError('API returned invalid JSON') from None
def sms(text,call=request):
 sid=required('TWILIO_ACCOUNT_SID');token=required('TWILIO_AUTH_TOKEN');sender=required('TWILIO_FROM');recipient=required('TWILIO_TO')
 if not sid.startswith('AC') or not sid[2:].isalnum():raise ValueError('Invalid account SID')
 auth=base64.b64encode((sid+':'+token).encode()).decode()
 return call('POST','https://api.twilio.com/2010-04-01/Accounts/'+sid+'/Messages.json',form={'From':sender,'To':recipient,'Body':text},headers={'Authorization':'Basic '+auth})
def sheet_url(name='SHEETY_URL'):
 url=required(name);parsed=urlparse(url)
 if parsed.scheme!='https' or parsed.hostname!='api.sheety.co' or parsed.username or parsed.password or parsed.query:raise ValueError('Use your HTTPS api.sheety.co endpoint')
 return url.rstrip('/')
def sheet_headers():return {'Authorization':'Bearer '+required('SHEETY_TOKEN')}
