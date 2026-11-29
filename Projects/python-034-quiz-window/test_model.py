import unittest
from model import Quiz,SAMPLE,parse_api
class Behavior(unittest.TestCase):
 def test_score_and_end(self):
  q=Quiz(SAMPLE);self.assertTrue(q.answer(True));self.assertFalse(q.answer(True));self.assertEqual(q.score,1)
  while q.current:q.answer(q.current['answer'])
  self.assertIsNone(q.current)
  with self.assertRaises(ValueError):q.answer(True)
 def test_api_response(self):
  rows=parse_api({'response_code':0,'results':[{'type':'boolean','question':'A &amp; B?','correct_answer':'True'}]})
  self.assertEqual(rows,[{'question':'A & B?','answer':True}])
  for data in [{'response_code':5},{'response_code':0,'results':[]}]:
   with self.assertRaises(ValueError):parse_api(data)
