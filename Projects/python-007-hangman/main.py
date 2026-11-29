from dataclasses import dataclass,field
import secrets
@dataclass
class Hangman:
    word:str
    lives:int=6
    guesses:set=field(default_factory=set)
    def __post_init__(self):
        self.word=self.word.lower()
        if not self.word.isascii()or not self.word.isalpha()or self.lives<1:raise ValueError('Use an ASCII word and positive lives.')
    @property
    def display(self):return ' '.join(c if c in self.guesses else '_'for c in self.word)
    @property
    def won(self):return set(self.word)<=self.guesses
    def guess(self,letter):
        if self.won or self.lives==0:raise ValueError('The round has ended.')
        letter=letter.strip().lower()
        if len(letter)!=1 or not letter.isascii()or not letter.isalpha():raise ValueError('Enter one letter.')
        if letter in self.guesses:return 'already guessed'
        self.guesses.add(letter)
        if letter not in self.word:self.lives-=1;return 'miss'
        return 'hit'
def main():
    game=Hangman(secrets.choice(('orchard','lantern','volcano','compass','jigsaw','harbor')))
    while game.lives and not game.won:
        print(game.display,'Lives:',game.lives)
        try:print(game.guess(input('Letter: ')))
        except ValueError as exc:print(exc)
    print('You win!' if game.won else 'The word was '+game.word)

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
