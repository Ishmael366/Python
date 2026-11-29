import argparse,turtle
from model import dots
def main():
 p=argparse.ArgumentParser();p.add_argument('--seed',type=int);args=p.parse_args();screen=turtle.Screen();screen.title('Dot Field');screen.bgcolor('#f5efdf');screen.setup(700,700);screen.tracer(0);pen=turtle.Turtle(visible=False);pen.penup()
 for x,y,colour in dots(seed=args.seed):pen.goto(x,y);pen.dot(22,colour)
 screen.update();screen.exitonclick()
if __name__=='__main__':main()
