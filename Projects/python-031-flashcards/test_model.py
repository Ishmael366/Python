import unittest,tempfile,random
from pathlib import Path
from model import Deck
class Behavior(unittest.TestCase):
 def test_learning_and_reopen(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);(p/'cards.csv').write_text('front,back\nbonjour,hello\nchat,cat\nbonjour,hello\n,invalid\n')
   deck=Deck(p/'cards.csv',p/'progress.json',random.Random(1));self.assertEqual(len(deck.cards),2)
   deck.next();deck.known();self.assertEqual(deck.remaining,1)
   deck=Deck(p/'cards.csv',p/'progress.json');self.assertEqual(deck.remaining,1);deck.next();deck.known();self.assertIsNone(deck.next())
   deck.reset();self.assertEqual(deck.remaining,2)
 def test_bad_csv(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);(p/'bad.csv').write_text('a,b\n1,2\n')
   with self.assertRaises(ValueError):Deck(p/'bad.csv',p/'progress.json')
