import csv,json,os,tempfile,random,hashlib
from pathlib import Path

def card_id(front,back):return hashlib.sha256((front+'\0'+back).encode()).hexdigest()
class Deck:
 def __init__(self,csv_path,progress_path,rng=None):
  self.progress_path=Path(progress_path);self.rng=rng or random.Random();self.cards={}
  with open(csv_path,newline='',encoding='utf-8-sig') as f:
   reader=csv.DictReader(f)
   if not {'front','back'}<=set(reader.fieldnames or []):raise ValueError('CSV needs front and back columns')
   for row in reader:
    front,back=((row.get(k,'') or '').strip() for k in ('front','back'))
    if front and back:self.cards[card_id(front,back)]={'front':front,'back':back}
  if not self.cards:raise ValueError('The deck has no complete cards')
  try:learned=json.loads(self.progress_path.read_text())
  except FileNotFoundError:learned=[]
  if not isinstance(learned,list) or not all(isinstance(x,str) for x in learned):raise ValueError('Invalid progress file')
  self.learned=set(learned);self.current=None
 def next(self):
  remaining=[key for key in self.cards if key not in self.learned]
  if not remaining:self.current=None;return None
  choices=[k for k in remaining if k!=self.current] or remaining
  self.current=self.rng.choice(choices);return self.cards[self.current]
 def persist(self,learned):
  self.progress_path.parent.mkdir(parents=True,exist_ok=True)
  fd,tmp=tempfile.mkstemp(dir=self.progress_path.parent,prefix='.progress-',text=True)
  try:
   with os.fdopen(fd,'w') as f:json.dump(sorted(learned),f);f.flush();os.fsync(f.fileno())
   os.replace(tmp,self.progress_path);self.learned=learned
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 def known(self):
  if self.current:self.persist(self.learned|{self.current})
 def reset(self):self.persist(set());self.current=None
 @property
 def remaining(self):return len(set(self.cards)-self.learned)
