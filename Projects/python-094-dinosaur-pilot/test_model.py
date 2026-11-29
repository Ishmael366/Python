import unittest
from PIL import Image,ImageDraw
from model import obstacle
class Behavior(unittest.TestCase):
 def test_day_night_and_cloud(self):
  for background,foreground in [('white','black'),('black','white')]:
   image=Image.new('RGB',(600,150),background);draw=ImageDraw.Draw(image);draw.rectangle((90,20,120,25),fill=foreground);self.assertFalse(obstacle(image));draw.rectangle((100,100,110,130),fill=foreground);self.assertTrue(obstacle(image))
