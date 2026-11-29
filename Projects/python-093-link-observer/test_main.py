import unittest
from main import crawl
class Behavior(unittest.TestCase):
 def test_cyclic_external_and_disallowed(self):
  pages={'https://example.com/':b'<title>Home</title><a href="/a">A</a><a href="https://elsewhere.test">Offsite</a><a href="/private">Private</a>','https://example.com/a':b'<title>Second</title><a href="/">Home</a>'};rows=crawl('https://example.com/',10,fetch=pages.__getitem__,allowed=lambda x:'private' not in x,sleep=lambda _:None);self.assertEqual([x['title'] for x in rows],['Home','Second'])
