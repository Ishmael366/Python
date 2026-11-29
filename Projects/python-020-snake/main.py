import turtle
from pathlib import Path
from model import Snake,load_best,save_best
def main():
 screen=turtle.Screen();screen.title('Snake — arrows to steer, space to restart');screen.setup(650,710);screen.bgcolor('#101c16');screen.tracer(0);state={'game':Snake()};parts=[];food=turtle.Turtle('circle');food.penup();food.color('#ecb77c');hud=turtle.Turtle(visible=False);hud.penup();hud.color('#e6ead6');path=Path(__file__).with_name('highscore.json')
 def draw():
  g=state['game']
  while len(parts)<len(g.body):
   t=turtle.Turtle('square');t.penup();t.shapesize(.9,.9);t.color('#b7d894');parts.append(t)
  for i,t in enumerate(parts):
   if i<len(g.body):x,y=g.body[i];t.goto((x-12)*24,(12-y)*24);t.showturtle()
   else:t.hideturtle()
  if g.food:x,y=g.food;food.goto((x-12)*24,(12-y)*24);food.showturtle()
  else:food.hideturtle()
  hud.clear();hud.goto(0,315);hud.write(f'Score {g.score}    Best {max(load_best(path),g.score)}'+('    Round over — space to restart'if g.over else''),align='center',font=('Arial',13,'normal'));screen.update()
 def tick():
  g=state['game'];was_over=g.over;g.tick()
  if g.over and not was_over:
   try:save_best(path,g.score)
   except OSError:pass
  draw();screen.ontimer(tick,110)
 def restart():state['game']=Snake()
 for name,key in [('up','Up'),('down','Down'),('left','Left'),('right','Right')]:screen.onkeypress(lambda n=name:state['game'].turn(n),key)
 screen.onkey(restart,'space');screen.listen();draw();screen.ontimer(tick,110);screen.mainloop()
if __name__=='__main__':main()
