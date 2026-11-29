import random,json
from pathlib import Path
DIRECTIONS={'up':(0,-1),'down':(0,1),'left':(-1,0),'right':(1,0)}
class Snake:
 def __init__(self,size=25,rng=None):
  self.size=size;self.rng=rng or random.Random();mid=size//2;self.body=[(mid,mid),(mid-1,mid),(mid-2,mid)];self.direction='right';self.pending='right';self.queued=False;self.score=0;self.over=False;self.food=self.new_food()
 def new_food(self):
  cells=[(x,y)for x in range(self.size)for y in range(self.size)if(x,y)not in self.body];return self.rng.choice(cells)if cells else None
 def turn(self,direction):
  if direction not in DIRECTIONS:raise ValueError('Invalid direction.')
  current=DIRECTIONS[self.direction];new=DIRECTIONS[direction]
  if not self.queued and new!=(-current[0],-current[1]):self.pending=direction;self.queued=True
 def tick(self):
  if self.over:return
  self.direction=self.pending;self.queued=False;dx,dy=DIRECTIONS[self.direction];head=(self.body[0][0]+dx,self.body[0][1]+dy);growing=head==self.food
  if not(0<=head[0]<self.size and 0<=head[1]<self.size)or head in(self.body if growing else self.body[:-1]):self.over=True;return
  self.body.insert(0,head)
  if growing:self.score+=1;self.food=self.new_food();self.over=self.food is None
  else:self.body.pop()
def load_best(path):
 try:return max(0,int(json.loads(Path(path).read_text())['best']))
 except (OSError,ValueError,KeyError,TypeError):return 0
def save_best(path,score):Path(path).write_text(json.dumps({'best':max(load_best(path),score)}))
