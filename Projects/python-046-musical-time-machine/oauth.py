import os,secrets,hashlib,base64,time,json
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlencode,urlparse,parse_qs
from urllib.request import Request,urlopen

def challenge(verifier):return base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
def authorize(client_id,port=8888):
 if not client_id:raise ValueError('Set SPOTIFY_CLIENT_ID for your registered application')
 verifier=secrets.token_urlsafe(48);state=secrets.token_urlsafe(24);redirect=f'http://127.0.0.1:{port}/callback';result={}
 class Callback(BaseHTTPRequestHandler):
  def log_message(self,*args):pass
  def do_GET(self):
   parsed=urlparse(self.path);params=parse_qs(parsed.query)
   if parsed.path!='/callback' or params.get('state',[''])[0]!=state or not params.get('code'):self.send_error(400,'Invalid OAuth callback');return
   result['code']=params['code'][0];self.send_response(200);self.send_header('Content-Type','text/plain');self.end_headers();self.wfile.write(b'Authorization received. Return to the terminal.')
 with HTTPServer(('127.0.0.1',port),Callback) as server:
  server.timeout=1;print('Open this authorization URL in your browser (callback must match the registered redirect URI):');print('https://accounts.spotify.com/authorize?'+urlencode({'client_id':client_id,'response_type':'code','redirect_uri':redirect,'scope':'playlist-modify-private user-read-private','state':state,'code_challenge_method':'S256','code_challenge':challenge(verifier)}));deadline=time.monotonic()+180
  while not result and time.monotonic()<deadline:server.handle_request()
 if not result:raise TimeoutError('Authorization was not completed within three minutes')
 data=urlencode({'grant_type':'authorization_code','code':result['code'],'redirect_uri':redirect,'client_id':client_id,'code_verifier':verifier}).encode()
 with urlopen(Request('https://accounts.spotify.com/api/token',data=data,headers={'Content-Type':'application/x-www-form-urlencoded'}),timeout=20) as response:tokens=json.load(response)
 return tokens['access_token']
