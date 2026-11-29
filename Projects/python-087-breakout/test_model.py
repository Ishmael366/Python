import unittest
from model import Game
class Behavior(unittest.TestCase):
 def test_paddle_bounce_and_miss(self):
  g=Game();g.launch();g.ball=[320,439];g.velocity=[0,200];g.tick(.05);self.assertLess(g.velocity[1],0)
  g.ball=[100,509];g.velocity=[0,200];g.tick(.02);self.assertEqual(g.lives,2);self.assertEqual(g.phase,'ready')
 def test_brick_win(self):
  g=Game();g.bricks=[[100,100]];g.launch();g.ball=[120,130];g.velocity=[0,-200];g.tick(.02);self.assertEqual(g.score,10);self.assertEqual(g.phase,'won')
