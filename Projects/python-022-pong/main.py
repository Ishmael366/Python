import turtle
from model import Pong
def main():
 s=turtle.Screen();s.title('Pong — W/S and arrows, space to serve');s.setup(900,650);s.bgcolor('#101c19');s.tracer(0);g=Pong();keys=set();paddles=[]
 for x in [-350,350]:
  p=turtle.Turtle('square');p.color('#d9e4b7');p.penup();p.shapesize(4.5,.6);p.goto(x,0);paddles.append(p)
 ball=turtle.Turtle('circle');ball.penup();ball.color('#efb989');ball.shapesize(.8,.8);hud=turtle.Turtle(visible=False);hud.penup();hud.color('#e4eddb')
 def tick():
  for key,side,dy in [('w','left',-1),('s','left',1),('Up','right',-1),('Down','right',1)]:
   if key in keys:g.move(side,-dy*12)
  g.tick();ball.goto(g.x,g.y);paddles[0].sety(g.left);paddles[1].sety(g.right);hud.clear();hud.goto(0,280);hud.write(f'{g.scores[0]}  :  {g.scores[1]}'+('   Space to serve'if g.serving else''),align='center',font=('Arial',20,'normal'));s.update();s.ontimer(tick,20)
 for key in ['w','s','Up','Down']:s.onkeypress(lambda k=key:keys.add(k),key);s.onkeyrelease(lambda k=key:keys.discard(k),key)
 s.onkey(g.serve,'space');s.listen();tick();s.mainloop()
if __name__=='__main__':main()
