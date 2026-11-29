from html import unescape
import json
from urllib.request import urlopen

SAMPLE=[{'question':'A Python tuple is immutable.','answer':True},{'question':'An HTTP 404 response means the page was found.','answer':False},{'question':'The CSS grid layout can arrange content in rows and columns.','answer':True},{'question':'The integer 2 is an odd number.','answer':False},{'question':'JSON object keys must be strings.','answer':True},{'question':'An HTML alt attribute describes an image.','answer':True}]

def parse_api(payload):
 if payload.get('response_code')!=0:raise ValueError('Trivia service could not provide questions. Try again later.')
 rows=[]
 for row in payload.get('results',[]):
  if row.get('type')=='boolean' and row.get('correct_answer') in ('True','False') and isinstance(row.get('question'),str):rows.append({'question':unescape(row['question']),'answer':row['correct_answer']=='True'})
 if not rows:raise ValueError('The response contained no usable true/false questions.')
 return rows

def online_questions():
 with urlopen('https://opentdb.com/api.php?amount=10&type=boolean',timeout=12) as response:return parse_api(json.load(response))

class Quiz:
 def __init__(self,questions):
  if not questions or any(not isinstance(q.get('question'),str) or not isinstance(q.get('answer'),bool) for q in questions):raise ValueError('Questions must have text and a boolean answer')
  self.questions=list(questions);self.index=0;self.score=0
 @property
 def current(self):return self.questions[self.index] if self.index<len(self.questions) else None
 def answer(self,value):
  if not isinstance(value,bool):raise ValueError('Choose True or False')
  if self.current is None:raise ValueError('Quiz has ended')
  correct=value==self.current['answer'];self.score+=int(correct);self.index+=1;return correct
