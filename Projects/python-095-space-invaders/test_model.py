import unittest,random
from model import Game
class Behavior(unittest.TestCase):
 def test_hit_and_win(self):
  g=Game(random.Random(1));g.enemies=[[320,100]];g.bullets=[[320,119]];g.tick(.02);self.assertEqual(g.score,10);self.assertEqual(g.phase,'won')
 def test_player_damage_and_shot_cooldown(self):
  g=Game();g.shoot();g.shoot();self.assertEqual(len(g.bullets),1);g.enemy_bullets=[[320,470]];g.tick(.02);self.assertEqual(g.lives,2);g.enemy_bullets=[[320,470]];g.tick(.02);self.assertEqual(g.lives,2)
 def test_invasion(self):
  g=Game();g.enemies=[[200,441]];g.tick(.01);self.assertEqual(g.phase,'lost')
