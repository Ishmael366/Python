import secrets
MOVES=('rock','paper','scissors')
def outcome(player,computer):
    player,computer=player.lower().strip(),computer.lower().strip()
    if player not in MOVES or computer not in MOVES:raise ValueError('Choose rock, paper, or scissors.')
    if player==computer:return 'draw'
    return 'win' if (player,computer) in {('rock','scissors'),('paper','rock'),('scissors','paper')} else 'lose'
def main():
    while True:
        move=input('Rock, paper, scissors, or quit: ').strip().lower()
        if move=='quit':return
        computer=secrets.choice(MOVES)
        try:print(f'Computer: {computer}. You {outcome(move,computer)}.')
        except ValueError as exc:print(exc)

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
