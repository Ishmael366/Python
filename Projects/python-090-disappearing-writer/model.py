class Session:
 def __init__(self,timeout=5):
  if timeout<=0:raise ValueError('Use a positive timeout')
  self.timeout=timeout;self.text='';self.last_activity=None;self.expirations=0
 def update(self,text,now):
  self.text=text;self.last_activity=now if text else None
 def remaining(self,now):return self.timeout if self.last_activity is None else max(0,self.timeout-(now-self.last_activity))
 def tick(self,now):
  if self.text and self.remaining(now)<=0:self.text='';self.last_activity=None;self.expirations+=1;return True
  return False
