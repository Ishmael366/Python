LINES=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
class Game:
 def __init__(self):self.board=['']*9;self.turn='X';self.result=None
 def move(self,index):
  if self.result is not None:raise ValueError('This round has ended')
  if type(index) is not int or not 0<=index<9 or self.board[index]:raise ValueError('Choose an empty square from 1 to 9')
  self.board[index]=self.turn
  if any(all(self.board[i]==self.turn for i in line) for line in LINES):self.result=self.turn
  elif all(self.board):self.result='draw'
  else:self.turn='O' if self.turn=='X' else 'X'
  return self.result
 def display(self):return '\n---+---+---\n'.join(' | '.join(self.board[i] or str(i+1) for i in range(row,row+3)) for row in (0,3,6))
