"""Synthetic fixtures verify calculations, not real course findings."""
import unittest,tempfile
from pathlib import Path
import pandas as pd,numpy as np
from main import analyze
class Behavior(unittest.TestCase):
 def test_calculations_with_explicit_synthetic_fixture(self):
  frames=[pd.DataFrame({'rooms':np.arange(50,dtype=float)+1,'distance':np.tile([1,2,3,4,5],10),'MEDV':np.arange(50,dtype=float)*2+3})]
  with tempfile.TemporaryDirectory() as directory:
   out=Path(directory);paths=[]
   for i,frame in enumerate(frames):
    path=out/('fixture-'+str(i)+'.csv');frame.to_csv(path,index=False);paths.append(str(path))
   report=analyze(paths,out)
   self.assertEqual(report['test_rows'],10);self.assertAlmostEqual(report['test_r2'],1);self.assertLess(report['test_rmse'],report['baseline_rmse'])
