"""Synthetic fixtures verify calculations, not real course findings."""
import unittest,tempfile
from pathlib import Path
import pandas as pd,numpy as np
from main import analyze
class Behavior(unittest.TestCase):
 def test_calculations_with_explicit_synthetic_fixture(self):
  frames=[pd.DataFrame({'Movie_Title':['Fixture '+str(i) for i in range(30)],'Release_Date':['2000-01-01']*30,'USD_Production_Budget':[1000*(i+1) for i in range(30)],'USD_Worldwide_Gross':[3000*(i+1)+100 for i in range(30)],'USD_Domestic_Gross':[2000*(i+1) for i in range(30)]})]
  with tempfile.TemporaryDirectory() as directory:
   out=Path(directory);paths=[]
   for i,frame in enumerate(frames):
    path=out/('fixture-'+str(i)+'.csv');frame.to_csv(path,index=False);paths.append(str(path))
   report=analyze(paths,out)
   self.assertAlmostEqual(report['slope'],3);self.assertAlmostEqual(report['test_r2'],1)
