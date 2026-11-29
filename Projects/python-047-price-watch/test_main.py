import unittest
from unittest.mock import Mock
from main import check,product
class Behavior(unittest.TestCase):
 def test_exact_price_and_delivery_gate(self):
  html=b'<script type="application/ld+json">{"@type":"Product","name":"Fixture kettle","offers":{"price":"19.99","priceCurrency":"USD"}}</script>';deliver=Mock();r=check('https://example.com/p',20,'reader@example.com',False,fetch=lambda _:html,deliver=deliver);self.assertTrue(r['below_target']);self.assertFalse(r['sent']);self.assertFalse(deliver.call_args.kwargs['send'])
 def test_missing(self):
  with self.assertRaises(ValueError):product('<h1>Access blocked</h1>')
