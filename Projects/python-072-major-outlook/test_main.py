"""Synthetic fixtures verify calculations, not real course findings."""
import unittest,tempfile
from pathlib import Path
import pandas as pd,numpy as np
from main import analyze
class Behavior(unittest.TestCase):
 def test_calculations_with_explicit_synthetic_fixture(self):
  frames=[pd.DataFrame({'Undergraduate Major':['Fixture A','Fixture B'],'Starting Median Salary':['$40,000','$50,000'],'Mid-Career Median Salary':['$60,000','$80,000'],'Mid-Career 10th Percentile Salary':['$30,000','$40,000'],'Mid-Career 90th Percentile Salary':['$90,000','$120,000'],'Group':['Arts','Science']})]
  with tempfile.TemporaryDirectory() as directory:
   out=Path(directory);paths=[]
   for i,frame in enumerate(frames):
    path=out/('fixture-'+str(i)+'.csv');frame.to_csv(path,index=False);paths.append(str(path))
   report=analyze(paths,out)
   self.assertEqual(report['highest_starting_major'],'Fixture B');self.assertEqual(report['analyzed_rows'],2)
