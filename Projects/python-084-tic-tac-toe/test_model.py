import unittest
from model import Game
class Behavior(unittest.TestCase):
 def test_win_and_illegal_move(self):
  g=Game()
  for move in [0,3,1,4,2]:g.move(move)
  self.assertEqual(g.result,'X')
  with self.assertRaises(ValueError):g.move(8)
 def test_draw(self):
  g=Game()
  for move in [0,1,2,4,3,5,7,6,8]:g.move(move)
  self.assertEqual(g.result,'draw')
 def test_occupied_does_not_change_turn(self):
  g=Game();g.move(0)
  with self.assertRaises(ValueError):g.move(0)
  self.assertEqual(g.turn,'O')
