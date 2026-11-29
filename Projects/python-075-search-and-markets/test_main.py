"""Synthetic fixtures verify calculations, not real course findings."""
import unittest,tempfile
from pathlib import Path
import pandas as pd,numpy as np
from main import analyze
class Behavior(unittest.TestCase):
 def test_calculations_with_explicit_synthetic_fixture(self):
  dates=pd.date_range('2020-01-01',periods=6,freq='MS');frames=[pd.DataFrame({'MONTH':dates,'TSLA_WEB_SEARCH':[1,2,3,4,5,6],'TSLA_USD_CLOSE':[10,20,30,40,50,60]}),pd.DataFrame({'DATE':dates,'CLOSE':[10,20,30,40,50,60]}),pd.DataFrame({'MONTH':dates,'BTC_NEWS_SEARCH':[1,2,3,4,5,6]}),pd.DataFrame({'MONTH':dates,'UE_BENEFITS_WEB_SEARCH':[1,2,3,4,5,6],'UNRATE':[2,3,4,5,6,7]})]
  with tempfile.TemporaryDirectory() as directory:
   out=Path(directory);paths=[]
   for i,frame in enumerate(frames):
    path=out/('fixture-'+str(i)+'.csv');frame.to_csv(path,index=False);paths.append(str(path))
   report=analyze(paths,out)
   self.assertEqual(report['Tesla']['overlap_months'],6);self.assertAlmostEqual(report['Bitcoin']['pearson_correlation'],1)
