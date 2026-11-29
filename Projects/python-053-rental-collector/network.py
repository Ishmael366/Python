import urllib.request,urllib.parse,json

def get(url,headers=None,limit=4000000):
 if urllib.parse.urlparse(url).scheme!='https':raise ValueError('Use HTTPS')
 request=urllib.request.Request(url,headers={'User-Agent':'CoursePortfolio/1.0 (personal educational use)',**(headers or {})})
 with urllib.request.urlopen(request,timeout=20) as response:
  data=response.read(limit+1)
  if len(data)>limit:raise ValueError('Response exceeds size limit')
  return data

def get_json(url,headers=None):return json.loads(get(url,headers))
