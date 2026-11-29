import unittest,tempfile
from pathlib import Path
from datetime import date
from main import due_birthdays,message
class Behavior(unittest.TestCase):
 def test_due_and_leap_policy(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'birthdays.csv';p.write_text('name,email,month,day\nAlex,alex@example.com,2,29\nSam,sam@example.com,3,1\n')
   self.assertEqual(due_birthdays(p,date(2025,2,28))[0]['name'],'Alex');self.assertEqual(due_birthdays(p,date(2024,2,28)),[])
   self.assertEqual(len(due_birthdays(p,date(2024,2,29))),1)
 def test_message(self):
  msg=message({'name':'Alex','email':'alex@example.com'},'sender@example.com');self.assertEqual(msg['To'],'alex@example.com');self.assertIn('Alex',msg.get_content())
