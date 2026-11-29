import math
class Game:
 def __init__(self):
  self.paddle=320.;self.ball=[320.,440.];self.velocity=[170.,-230.];self.bricks=[[34+c*76,65+r*29] for r in range(5) for c in range(8)];self.score=0;self.lives=3;self.phase='ready'
 def move(self,x):self.paddle=max(45,min(595,float(x)))
 def launch(self):
  if self.phase=='ready':self.phase='playing'
 def tick(self,dt):
  if not 0<=dt<=.1:raise ValueError('Use a time step from 0 to 0.1 seconds')
  if self.phase!='playing':self.ball=[self.paddle,440.];return
  steps=max(1,math.ceil(dt/.008));step=dt/steps
  for _ in range(steps):
   old=self.ball[:];self.ball[0]+=self.velocity[0]*step;self.ball[1]+=self.velocity[1]*step;x,y=self.ball
   if x<8:self.ball[0]=8;self.velocity[0]=abs(self.velocity[0])
   if x>632:self.ball[0]=632;self.velocity[0]=-abs(self.velocity[0])
   if y<8:self.ball[1]=8;self.velocity[1]=abs(self.velocity[1])
   if self.velocity[1]>0 and old[1]<=444 and y>=444 and abs(x-self.paddle)<=53:
    self.ball[1]=444;self.velocity=[max(-240,min(240,(x-self.paddle)*5)),-max(210,abs(self.velocity[1]))]
   for brick in self.bricks[:]:
    bx,by=brick
    if bx-8<=x<=bx+68+8 and by-8<=y<=by+20+8:
     self.bricks.remove(brick);self.score+=10
     if old[0]<bx-8 or old[0]>bx+76:self.velocity[0]*=-1
     else:self.velocity[1]*=-1
     break
   if not self.bricks:self.phase='won';return
   if y>510:
    self.lives-=1;self.phase='ready' if self.lives else 'lost';self.ball=[self.paddle,440.];self.velocity=[170.,-230.];return
