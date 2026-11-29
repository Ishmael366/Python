import turtle
from model import Crossing
def main():
 s=turtle.Screen();s.title('Turtle Crossing — arrows to move, space to restart');s.setup(720,650);s.bgcolor('#e5dfcc');s.tracer(0);state={'g':Crossing()};player=turtle.Turtle('turtle');player.penup();player.color('#3c654a');player.setheading(90);cars=[];hud=turtle.Turtle(visible=False);hud.penup();hud.color('#263e30')
 def tick():
  g=state['g'];g.tick();player.goto(g.x,g.y)
  while len(cars)<len(g.cars):
   c=turtle.Turtle('square');c.penup();c.shapesize(.9,2);c.color(['#ae6655','#77939a','#bf9c60'][len(cars)%3]);cars.append(c)
  for i,c in enumerate(cars):
   if i<len(g.cars):c.goto(*g.cars[i]);c.showturtle()
   else:c.hideturtle()
  hud.clear();hud.goto(0,285);hud.write(f'Level {g.level}'+(' — Collision! Space to retry'if g.over else''),align='center',font=('Arial',15,'normal'));s.update();s.ontimer(tick,30)
 for key,dx,dy in [('Up',0,20),('Left',-20,0),('Right',20,0)]:s.onkeypress(lambda x=dx,y=dy:state['g'].move(x,y),key)
 s.onkey(lambda:state.update(g=Crossing()),'space');s.listen();tick();s.mainloop()
if __name__=='__main__':main()
