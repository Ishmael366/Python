"""Synthetic fixtures verify calculations, not real course findings."""
import unittest,tempfile
from pathlib import Path
import pandas as pd,numpy as np
from main import analyze
class Behavior(unittest.TestCase):
 def test_calculations_with_explicit_synthetic_fixture(self):
  frames=[pd.DataFrame({'App':['Fixture A','Fixture B'],'Category':['TOOLS','ART'],'Rating':[4.5,4.0],'Reviews':[10,20],'Size':['10M','500k'],'Installs':['1,000+','500+'],'Type':['Free','Paid'],'Price':['0','$2.00'],'Genres':['Tools','Art;Design']})]
  with tempfile.TemporaryDirectory() as directory:
   out=Path(directory);paths=[]
   for i,frame in enumerate(frames):
    path=out/('fixture-'+str(i)+'.csv');frame.to_csv(path,index=False);paths.append(str(path))
   report=analyze(paths,out)
   self.assertEqual(report['distinct_valid_apps'],2);self.assertEqual(report['genre_counts']['Design'],1)
