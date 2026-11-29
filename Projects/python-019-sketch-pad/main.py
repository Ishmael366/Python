import turtle
from model import Sketch
def main():
 s=turtle.Screen();s.title('Sketch Pad — W/S draw, A/D turn, C clear');s.setup(900,650);s.bgcolor('#f3efdf');pen=turtle.Turtle();pen.color('#365c49');pen.width(3);model=Sketch()
 def move(d):pen.goto(*model.move(d))
 def turn(d):model.turn(d);pen.setheading(model.heading)
 def clear():model.clear();pen.clear();pen.penup();pen.home();pen.pendown()
 for key,d in [('w',12),('s',-12)]:s.onkeypress(lambda d=d:move(d),key)
 for key,d in [('a',12),('d',-12)]:s.onkeypress(lambda d=d:turn(d),key)
 s.onkey(clear,'c');s.listen();s.mainloop()
if __name__=='__main__':main()
