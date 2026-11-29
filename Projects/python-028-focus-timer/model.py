class Timer:
 def __init__(self,work=1500,short=300,long=1200):
  if min(work,short,long)<=0:raise ValueError('Durations must be positive.')
  self.durations={'Work':work,'Short break':short,'Long break':long};self.reset()
 def reset(self):self.phase='Work';self.remaining=self.durations['Work'];self.completed=0;self.running=False
 def start(self):self.running=True
 def pause(self):self.running=False
 def advance(self,seconds):
  if seconds<0:raise ValueError('Elapsed time cannot be negative.')
  if not self.running:return
  while seconds>=self.remaining:
   seconds-=self.remaining
   if self.phase=='Work':self.completed+=1;self.phase='Long break'if self.completed%4==0 else'Short break'
   else:self.phase='Work'
   self.remaining=self.durations[self.phase]
  self.remaining-=seconds
