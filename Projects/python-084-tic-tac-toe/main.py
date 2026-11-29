from model import Game
def main():
 game=Game();print('Tic Tac Toe · two players')
 while game.result is None:
  print(game.display())
  try:game.move(int(input(game.turn+' square 1–9 (Ctrl-C to exit): '))-1)
  except ValueError as e:print(e)
  except (EOFError,KeyboardInterrupt):print('\nGame closed.');return
 print(game.display());print('Draw.' if game.result=='draw' else game.result+' wins!')
if __name__=='__main__':main()
