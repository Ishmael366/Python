import unittest,tempfile,csv
from pathlib import Path
from main import listings,export,submit_form
class Behavior(unittest.TestCase):
 def test_dedup_csv_and_gate(self):
  item='<article><address>1 Fixture St</address><span data-test="property-card-price">$2,000/mo</span><a href="/home/1">View</a></article>';rows=listings(item*2,'https://example.com');self.assertEqual(len(rows),1);self.assertEqual(rows[0]['url'],'https://example.com/home/1')
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'r.csv';export(rows,p);self.assertEqual(list(csv.DictReader(p.open()))[0]['price'],'$2,000/mo')
   with self.assertRaises(FileExistsError):export(rows,p)
  with self.assertRaises(ValueError):submit_form(None,rows,'https://example.com',{})
