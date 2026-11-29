import argparse,json
from PIL import Image
from model import palette
def main():
 p=argparse.ArgumentParser(description='Extract a colour palette from a local image.');p.add_argument('image');p.add_argument('--count',type=int,default=6);a=p.parse_args()
 try:
  with Image.open(a.image) as img:print(json.dumps(palette(img,a.count),indent=2))
 except (ValueError,OSError) as e:p.error(str(e))
if __name__=='__main__':main()
