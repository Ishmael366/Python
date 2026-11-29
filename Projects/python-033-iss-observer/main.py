import argparse,json
from model import observe
def main():
 p=argparse.ArgumentParser(description='One-shot ISS proximity and darkness check. Coordinates are sent to the public sunrise API only when you run this command.');p.add_argument('--lat',type=float,required=True);p.add_argument('--lon',type=float,required=True);p.add_argument('--distance',type=float,default=500);a=p.parse_args()
 try:
  if not -90<=a.lat<=90 or not -180<=a.lon<=180 or a.distance<=0:p.error('Use valid coordinates and a positive distance')
  print(json.dumps(observe(a.lat,a.lon,a.distance),indent=2))
 except (ValueError,OSError,KeyError) as e:p.exit(1,str(e)+'\n')
if __name__=='__main__':main()
