import unittest
from PIL import Image
from model import palette
class Behavior(unittest.TestCase):
 def test_exact_colours(self):
  im=Image.new('RGB',(2,2),'red');im.putpixel((0,0),(0,0,255));rows=palette(im,2);self.assertEqual(rows[0]['hex'],'#ff0000');self.assertEqual(rows[0]['percent'],75);self.assertEqual(len(rows),2)
 def test_transparency(self):
  with self.assertRaises(ValueError):palette(Image.new('RGBA',(2,2),(0,0,0,0)))
