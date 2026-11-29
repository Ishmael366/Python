import tkinter as tk,time
from model import Game
def main():
 root=tk.Tk();root.title('Star Patrol');canvas=tk.Canvas(root,width=640,height=550,bg='#101626',highlightthickness=0);canvas.pack();state={'game':Game(),'left':False,'right':False,'shoot':False,'last':time.monotonic()}
 for key,flag in [('Left','left'),('Right','right'),('space','shoot')]:
  root.bind('<'+key+'>',lambda e,f=flag:state.update({f:True}));root.bind('<KeyRelease-'+key+'>',lambda e,f=flag:state.update({f:False}))
 root.bind('<r>',lambda e:state.update(game=Game()))
 def tick():
  now=time.monotonic();dt=min(now-state['last'],.05);state['last']=now;g=state['game']
  if g.phase=='playing':g.move(int(state['right'])-int(state['left']),dt)
  if state['shoot']:g.shoot()
  g.tick(dt);canvas.delete('all');canvas.create_text(20,25,text=f'Score {g.score}   Lives {g.lives}',anchor='w',fill='white',font=('Helvetica',14))
  for x,y in g.enemies:canvas.create_polygon(x-18,y+12,x-18,y-4,x-8,y-14,x+8,y-14,x+18,y-4,x+18,y+12,x+7,y+5,x,y+12,x-7,y+5,fill='#b3d8a2',outline='')
  x=g.player;canvas.create_polygon(x-22,493,x,467,x+22,493,fill='#90bee5' if not g.invulnerable else '#ebc88e')
  for bullets,colour in [(g.bullets,'#f6e6aa'),(g.enemy_bullets,'#eaa39b')]:
   for x,y in bullets:canvas.create_rectangle(x-2,y-7,x+2,y+7,fill=colour,outline='')
  canvas.create_text(320,530,text='Arrows to move · Hold space to fire · R to restart',fill='#b4bfd1')
  if g.phase!='playing':canvas.create_text(320,285,text=('Sector cleared!' if g.phase=='won' else 'Patrol ended.')+' R to play again.',fill='white',font=('Helvetica',22))
  root.after(16,tick)
 tick();root.mainloop()
if __name__=='__main__':main()
