import random
COLOURS=('red','orange','gold','green','blue','purple')
class Race:
 def __init__(self,finish=540,rng=None):self.positions=[0]*6;self.finish=finish;self.rng=rng or random.Random();self.winners=[]
 def step(self):
  if self.winners:return self.winners
  self.positions=[p+self.rng.randint(0,9)for p in self.positions];self.winners=[i for i,p in enumerate(self.positions)if p>=self.finish];return self.winners
