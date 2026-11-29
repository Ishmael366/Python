import json,os,secrets,string,tempfile
from pathlib import Path

def password(length=20):
    if not isinstance(length,int) or not 12<=length<=128:raise ValueError('Choose a length from 12 to 128')
    groups=[string.ascii_lowercase,string.ascii_uppercase,string.digits,'!#$%&()*+,-.:;<=>?@[]^_{|}~']
    chars=[secrets.choice(group) for group in groups]+[secrets.choice(''.join(groups)) for _ in range(length-4)]
    secrets.SystemRandom().shuffle(chars)
    return ''.join(chars)

class Notebook:
    def __init__(self,path):
        self.path=Path(path)
        try:self.data=json.loads(self.path.read_text())
        except FileNotFoundError:self.data={}
        if not isinstance(self.data,dict):raise ValueError('Invalid notebook file')
        for key,value in self.data.items():
            if not isinstance(key,str) or not isinstance(value,dict) or not all(isinstance(value.get(k),str) for k in ('site','username','password')):raise ValueError('Invalid notebook entry')
    def find(self,site):return self.data.get(site.strip().casefold())
    def save(self,site,username,secret,replace=False):
        if not all(isinstance(x,str) and x.strip() for x in (site,username,secret)):raise ValueError('Complete all three fields')
        key=site.strip().casefold()
        if key in self.data and not replace:raise FileExistsError('This site already exists')
        updated={**self.data,key:{'site':site.strip(),'username':username.strip(),'password':secret}}
        self.path.parent.mkdir(parents=True,exist_ok=True)
        fd,tmp=tempfile.mkstemp(dir=self.path.parent,prefix='.accounts-',text=True)
        try:
            with os.fdopen(fd,'w') as f:json.dump(updated,f,indent=2);f.flush();os.fsync(f.fileno())
            os.chmod(tmp,0o600);os.replace(tmp,self.path);self.data=updated
        finally:
            if os.path.exists(tmp):os.unlink(tmp)
