"""Synthetic fixtures verify calculations, not real course findings."""
import unittest,tempfile
from pathlib import Path
import pandas as pd,numpy as np
from main import analyze
class Behavior(unittest.TestCase):
 def test_calculations_with_explicit_synthetic_fixture(self):
  frames=[pd.DataFrame({'set_num':['F1','F2'],'name':['Fixture one','Fixture two'],'year':[2000,2001],'theme_id':[1,1],'num_parts':[10,20]}),pd.DataFrame({'id':[1],'name':['Fixture theme']}),pd.DataFrame({'id':[1,2],'name':['Blue','Clear'],'is_trans':['f','t']})]
  with tempfile.TemporaryDirectory() as directory:
   out=Path(directory);paths=[]
   for i,frame in enumerate(frames):
    path=out/('fixture-'+str(i)+'.csv');frame.to_csv(path,index=False);paths.append(str(path))
   report=analyze(paths,out)
   self.assertEqual(report['sets'],2);self.assertEqual(report['transparent_colors'],1);self.assertEqual(report['unmatched_theme_ids'],0)
