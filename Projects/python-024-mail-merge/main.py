import argparse
from pathlib import Path
from model import merge
def main():
 p=argparse.ArgumentParser();here=Path(__file__).parent;p.add_argument('--names',type=Path,default=here/'sample_names.txt');p.add_argument('--template',type=Path,default=here/'sample_template.txt');p.add_argument('--out',type=Path,default=Path('letters'));a=p.parse_args();files=merge(a.template.read_text(),a.names.read_text().splitlines(),a.out);print(f'Created {len(files)} local letters. No messages were sent.')
if __name__=='__main__':main()
