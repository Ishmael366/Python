import turtle
from model import Race,COLOURS
def main():
 screen=turtle.Screen();screen.title('Turtle Race');screen.setup(750,500);screen.bgcolor('#f1efdf');screen.tracer(0);bet=screen.textinput('Pick a racer',', '.join(COLOURS));race=Race();runners=[]
 for i,c in enumerate(COLOURS):
  t=turtle.Turtle('turtle');t.color(c);t.penup();t.goto(-270,150-i*60);runners.append(t)
 line=turtle.Turtle(visible=False);line.penup();line.goto(270,-200);line.pendown();line.goto(270,210);screen.update()
 def tick():
  winners=race.step()
  for i,t in enumerate(runners):t.goto(-270+race.positions[i],150-i*60)
  screen.update()
  if winners:
   names=', '.join(COLOURS[i]for i in winners);line.penup();line.goto(0,-220);line.write(('Winners: 'if len(winners)>1 else'Winner: ')+names+(' — your pick wins!'if bet and bet.lower()in[COLOURS[i]for i in winners]else''),align='center',font=('Arial',16,'normal'));screen.update()
  else:screen.ontimer(tick,35)
 screen.ontimer(tick,200);screen.mainloop()
if __name__=='__main__':main()
