import secrets
class GuessGame:
    def __init__(self,secret,attempts):
        if not 1<=secret<=100 or attempts<1:raise ValueError('Secret must be 1–100 and attempts positive.')
        self.secret,self.remaining,self.won=secret,attempts,False
    def guess(self,value):
        if self.won or not self.remaining:raise ValueError('The round has ended.')
        if not 1<=value<=100:raise ValueError('Guess between 1 and 100.')
        self.remaining-=1
        if value==self.secret:self.won=True;return 'correct'
        return 'too high'if value>self.secret else'too low'
def main():
    difficulty=input('Easy (10 attempts) or hard (5): ').strip().lower()
    if difficulty not in ('easy','hard'):raise ValueError('Choose easy or hard.')
    game=GuessGame(secrets.randbelow(100)+1,10 if difficulty=='easy'else 5)
    while game.remaining and not game.won:
        print('Attempts remaining:',game.remaining)
        try:print(game.guess(int(input('Guess: '))))
        except ValueError as exc:print(exc)
    print('You found it!'if game.won else f'The number was {game.secret}.')

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
