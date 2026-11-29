import unittest
from main import extract
class Behavior(unittest.TestCase):
 def test_links_duplicates_and_unsafe_protocols(self):
  source='<article><h2><a href="/a">One &amp; two</a></h2><p>Summary</p></article><article><a href="/a">Duplicate</a></article><article><a href="javascript:bad()">Bad</a></article><article>Missing</article>'
  self.assertEqual(extract(source,'https://example.com'),[{'title':'One & two','url':'https://example.com/a','summary':'Summary'}])
