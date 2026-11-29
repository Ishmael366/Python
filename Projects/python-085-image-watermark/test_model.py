import unittest
from PIL import Image
from model import watermark
class Behavior(unittest.TestCase):
 def test_copy_and_alpha(self):
  image=Image.new('RGB',(500,300),'blue');before=image.tobytes();result=watermark(image,'Test');self.assertEqual(image.tobytes(),before);self.assertEqual(result.size,image.size);self.assertNotEqual(result.convert('RGB').tobytes(),before)
 def test_validation(self):
  with self.assertRaises(ValueError):watermark(Image.new('RGB',(10,10)),'Too long to fit')
