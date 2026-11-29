from pathlib import Path
import pandas as pd
class Atlas:
 def __init__(self,path=None):
  self.table=pd.read_csv(path or Path(__file__).with_name('states.csv'));self.lookup={name.casefold():name for name in self.table.state};self.found=set()
  if len(self.table)!=50 or self.table.state.duplicated().any():raise ValueError('Expected 50 unique states')
 def answer(self,value):
  name=self.lookup.get(value.strip().casefold())
  if name is None:return None,'Unknown state'
  if name in self.found:return None,'Already found'
  self.found.add(name);row=self.table[self.table.state==name].iloc[0];return (name,int(row.col),int(row.row)),'Correct'
 def save_missed(self,path):self.table[~self.table.state.isin(self.found)][['state']].to_csv(path,index=False,mode='x')
