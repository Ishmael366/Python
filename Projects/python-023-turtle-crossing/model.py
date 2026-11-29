import random
class Crossing:
 def __init__(self,rng=None):self.rng=rng or random.Random();self.x=0;self.y=-260;self.level=1;self.cars=[];self.over=False
 def move(self,dx=0,dy=20):
  if self.over:return
  self.x=max(-280,min(280,self.x+dx));self.y+=dy
  if self.y>=270:self.level+=1;self.x=0;self.y=-260;self.cars=[]
 def tick(self):
  if self.over:return
  if self.rng.random()<.09:self.cars.append([340,self.rng.choice(range(-200,221,60))])
  for car in self.cars:car[0]-=3+self.level*1.1
  self.cars=[car for car in self.cars if car[0]>-360]
  self.over=any(abs(x-self.x)<28 and abs(y-self.y)<20 for x,y in self.cars)
