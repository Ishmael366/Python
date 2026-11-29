import secrets,string
def generate(letters,digits,symbols,rng=None):
    counts=(letters,digits,symbols)
    if any(not isinstance(x,int) or x<0 for x in counts) or not sum(counts):raise ValueError('Use nonnegative character counts with at least one character.')
    rng=rng or secrets.SystemRandom();groups=(string.ascii_letters,string.digits,'!#$%&()*+?@')
    result=[rng.choice(chars) for chars,count in zip(groups,counts) for _ in range(count)];rng.shuffle(result)
    return ''.join(result)
def main():print(generate(int(input('Letters: ')),int(input('Digits: ')),int(input('Symbols: '))))

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
