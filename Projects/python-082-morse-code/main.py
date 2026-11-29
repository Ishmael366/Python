import argparse
from model import encode,decode
def main():
 p=argparse.ArgumentParser(description='Convert English letters and digits to Morse, or decode dot/dash Morse.');p.add_argument('text');p.add_argument('--decode',action='store_true');args=p.parse_args()
 try:print((decode if args.decode else encode)(args.text))
 except ValueError as e:p.error(str(e))
if __name__=='__main__':main()
