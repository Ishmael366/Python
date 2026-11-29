from math import cos,sin,radians
class Sketch:
 def __init__(self):self.x=0.;self.y=0.;self.heading=0.;self.lines=[]
 def turn(self,degrees):self.heading=(self.heading+degrees)%360
 def move(self,distance):
  old=(self.x,self.y);self.x+=cos(radians(self.heading))*distance;self.y+=sin(radians(self.heading))*distance;self.lines.append((old,(self.x,self.y)));return self.x,self.y
 def clear(self):self.__init__()
