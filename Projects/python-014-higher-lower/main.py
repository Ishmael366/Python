import argparse,json,secrets
DATA=[{'name':'Atlas Studio','count':125000},{'name':'Cedar Camp','count':82000},{'name':'Harbor Notes','count':540000},{'name':'Orbit Kitchen','count':310000},{'name':'Juniper Arts','count':920000},{'name':'North Trail','count':46000}]
def choose(a,b,choice):
    if choice not in ('a','b'):raise ValueError('Choose A or B.')
    if a['count']==b['count']:return True
    return (a['count']>b['count'])==(choice=='a')
def load(path):
    data=json.loads(open(path,encoding='utf-8').read())if path else DATA
    if len(data)<2 or any(not isinstance(x.get('name'),str)or not isinstance(x.get('count'),int)or x['count']<0 for x in data):raise ValueError('Provide at least two named entries with nonnegative integer counts.')
    return data
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--data',help='JSON array of name/count entries');args=parser.parse_args();remaining=list(load(args.data));a=remaining.pop(secrets.randbelow(len(remaining)));score=0
    if not args.data:print('Sample game: these channels and their audience counts are fictional.')
    while remaining:
        b=remaining.pop(secrets.randbelow(len(remaining)));print(f'A: {a["name"]}. B: {b["name"]}.')
        if not choose(a,b,input('Which has more followers? A/B: ').strip().lower()):print('Final score:',score);return
        score+=1;print('Correct! Score:',score);a=b
    print('You completed the set. Score:',score)

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
