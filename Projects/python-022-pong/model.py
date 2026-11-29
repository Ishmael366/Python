class Pong:
 def __init__(self):self.left=0.;self.right=0.;self.scores=[0,0];self.reset_ball(1);self.serving=True
 def reset_ball(self,direction):self.x=self.y=0.;self.vx=6*direction;self.vy=3.;self.serving=True
 def move(self,side,distance):
  if side not in('left','right'):raise ValueError('Unknown paddle.')
  setattr(self,side,max(-220,min(220,getattr(self,side)+distance)))
 def serve(self):self.serving=False
 def tick(self):
  if self.serving:return
  previous=self.x;self.x+=self.vx;self.y+=self.vy
  if abs(self.y)>=270:self.y=max(-270,min(270,self.y));self.vy=-self.vy
  if self.vx<0 and previous>=-330 and self.x<=-330 and abs(self.y-self.left)<55:self.x=-330;self.vx=abs(self.vx)*1.04;self.vy+=(self.y-self.left)*.03
  elif self.vx>0 and previous<=330 and self.x>=330 and abs(self.y-self.right)<55:self.x=330;self.vx=-abs(self.vx)*1.04;self.vy+=(self.y-self.right)*.03
  if self.x<-410:self.scores[1]+=1;self.reset_ball(1)
  elif self.x>410:self.scores[0]+=1;self.reset_ball(-1)
