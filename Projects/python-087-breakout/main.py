import tkinter as tk,time
from model import Game
def main():
 root=tk.Tk();root.title('Brick Breaker');canvas=tk.Canvas(root,width=640,height=550,bg='#101d25',highlightthickness=0);canvas.pack();state={'game':Game(),'last':time.monotonic(),'left':False,'right':False}
 root.bind('<Left>',lambda e:state.update(left=True));root.bind('<Right>',lambda e:state.update(right=True));root.bind('<KeyRelease-Left>',lambda e:state.update(left=False));root.bind('<KeyRelease-Right>',lambda e:state.update(right=False));canvas.bind('<Motion>',lambda e:state['game'].move(e.x));root.bind('<space>',lambda e:state['game'].launch());root.bind('<r>',lambda e:state.update(game=Game()));canvas.bind('<Button-1>',lambda e:state['game'].launch())
 def tick():
  now=time.monotonic();dt=min(now-state['last'],.05);state['last']=now;g=state['game'];g.move(g.paddle+(int(state['right'])-int(state['left']))*400*dt);g.tick(dt);canvas.delete('all')
  for x,y in g.bricks:canvas.create_rectangle(x,y,x+68,y+20,fill=['#efab7f','#e6d397','#99c8ac','#72a7c0','#b7a3c5'][int((y-65)/29)],outline='')
  canvas.create_rectangle(g.paddle-45,452,g.paddle+45,466,fill='#e6ead7',outline='');x,y=g.ball;canvas.create_oval(x-8,y-8,x+8,y+8,fill='#f5cd7c',outline='');canvas.create_text(20,25,text=f'Score {g.score}   Lives {g.lives}',anchor='w',fill='white',font=('Helvetica',14));canvas.create_text(320,530,text='Mouse or arrows to move · Space / click to launch · R to restart',fill='#bac7ca')
  if g.phase!='playing':canvas.create_text(320,300,text={'ready':'Ready? Space to launch.','won':'All bricks cleared! R to play again.','lost':'Round over. R to play again.'}[g.phase],fill='white',font=('Helvetica',20))
  root.after(16,tick)
 tick();root.mainloop()
if __name__=='__main__':main()
