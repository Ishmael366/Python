import random
class Game:
 def __init__(self,rng=None):
  self.rng=rng or random.Random();self.player=320.;self.enemies=[[75+c*60,70+r*42] for r in range(4) for c in range(9)];self.bullets=[];self.enemy_bullets=[];self.direction=1;self.cooldown=0.;self.enemy_timer=.7;self.score=0;self.lives=3;self.invulnerable=0.;self.phase='playing'
 def move(self,direction,dt):self.player=max(20,min(620,self.player+direction*320*dt))
 def shoot(self):
  if self.phase=='playing' and self.cooldown<=0:self.bullets.append([self.player,465.]);self.cooldown=.25
 def tick(self,dt):
  if not 0<=dt<=.1:raise ValueError('Use small positive time steps')
  if self.phase!='playing':return
  self.cooldown=max(0,self.cooldown-dt);self.invulnerable=max(0,self.invulnerable-dt);speed=32+(36-len(self.enemies))*1.4
  for enemy in self.enemies:enemy[0]+=self.direction*speed*dt
  if self.enemies and (max(x for x,y in self.enemies)>615 or min(x for x,y in self.enemies)<25):
   self.direction*=-1
   for enemy in self.enemies:enemy[1]+=15;enemy[0]=max(25,min(615,enemy[0]))
  for bullet in self.bullets[:]:
   bullet[1]-=460*dt
   target=next((e for e in self.enemies if abs(bullet[0]-e[0])<20 and abs(bullet[1]-e[1])<16),None)
   if target:self.enemies.remove(target);self.bullets.remove(bullet);self.score+=10
   elif bullet[1]<0:self.bullets.remove(bullet)
  self.enemy_timer-=dt
  if self.enemy_timer<=0 and self.enemies:self.enemy_timer=max(.25,.9-len(self.enemies)*.005);x,y=self.rng.choice(self.enemies);self.enemy_bullets.append([x,y+15])
  for bullet in self.enemy_bullets[:]:
   bullet[1]+=230*dt
   if abs(bullet[0]-self.player)<22 and abs(bullet[1]-480)<15:
    self.enemy_bullets.remove(bullet)
    if not self.invulnerable:self.lives-=1;self.invulnerable=1.2
   elif bullet[1]>530:self.enemy_bullets.remove(bullet)
  if not self.enemies:self.phase='won'
  elif self.lives<=0 or max(y for x,y in self.enemies)>440:self.phase='lost'
