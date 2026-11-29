import argparse,json
from model import duplicates
def main():
 p=argparse.ArgumentParser(description='Report identical files by size and SHA-256. No files are moved or deleted.');p.add_argument('folder');a=p.parse_args()
 try:print(json.dumps(duplicates(a.folder),indent=2))
 except ValueError as e:p.error(str(e))
if __name__=='__main__':main()
