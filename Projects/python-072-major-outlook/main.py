import argparse,json,html,hashlib,urllib.request,io,tempfile
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
plt.rcParams.update({'figure.figsize':(11,6),'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':160})

def require(frame,columns):
 missing=set(columns)-set(frame.columns)
 if missing:raise ValueError('Missing dataset columns: '+', '.join(sorted(missing)))
 return frame.copy()
def money(series):return pd.to_numeric(series.astype(str).str.replace(r'[$,]','',regex=True),errors='coerce')
def read(path):return pd.read_csv(path)
def chart(fig,out,name):fig.tight_layout();fig.savefig(out/(name+'.png'));plt.close(fig)
def bar(series,out,name,title,ylabel='Count'):
 fig,ax=plt.subplots();series.plot.bar(ax=ax,color='#376c65');ax.set_title(title);ax.set_ylabel(ylabel);chart(fig,out,name)
def fetch(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'CourseAnalytics/1.0'}),timeout=45) as response:data=response.read(25000001)
 if len(data)>25000000:raise ValueError('Dataset exceeds 25 MB limit')
 return data

def finish(report,out,source,notes):
 report['data_source']=source;report['generated_utc']=datetime.now(timezone.utc).isoformat();report['limitations']=notes
 (out/'report.json').write_text(json.dumps(report,indent=2,default=str,allow_nan=False)+'\n')
 images=''.join(f'<figure><img src="{p.name}" alt="{html.escape(p.stem.replace("-"," "))}"><figcaption>{html.escape(p.stem.replace("-"," "))}</figcaption></figure>' for p in sorted(out.glob('*.png')))
 interactive=''.join(f'<p><a href="{p.name}">{html.escape(p.stem.replace("-"," "))} — interactive chart</a></p>' for p in sorted(out.glob('*-interactive.html')))
 (out/'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(TITLE)+'</title><style>body{font:18px/1.65 system-ui;color:#263d3c;background:#f7f7f2;max-width:1100px;margin:auto;padding:48px 24px}h1{font-size:48px}img{max-width:100%;height:auto}figure{margin:40px 0}pre{white-space:pre-wrap;background:white;padding:24px;border-radius:16px}a{color:#27695b}footer{margin-top:48px;font-size:14px}</style><h1>'+html.escape(TITLE)+'</h1><p>'+html.escape(notes)+'</p>'+images+interactive+'<h2>Computed findings and methods</h2><pre>'+html.escape(json.dumps(report,indent=2,default=str))+'</pre><footer>Source: '+html.escape(source)+'</footer></html>')
 return report

TITLE='Major Outlook'
def analyze(inputs,out):
 f=require(read(inputs[0]),['Undergraduate Major','Starting Median Salary','Mid-Career Median Salary','Mid-Career 10th Percentile Salary','Mid-Career 90th Percentile Salary','Group']);original=len(f)
 for name in f.columns:
  if 'Salary' in name:f[name]=money(f[name])
 f=f.dropna(subset=['Undergraduate Major','Starting Median Salary','Mid-Career Median Salary','Mid-Career 10th Percentile Salary','Mid-Career 90th Percentile Salary']).drop_duplicates('Undergraduate Major');f['spread']=f['Mid-Career 90th Percentile Salary']-f['Mid-Career 10th Percentile Salary'];f['growth']=f['Mid-Career Median Salary']-f['Starting Median Salary'];f=f[(f.spread>=0)&(f['Starting Median Salary']>0)]
 if f.empty:raise ValueError('No valid salary rows')
 bar(f.nlargest(10,'Starting Median Salary').set_index('Undergraduate Major')['Starting Median Salary'],out,'starting-salaries','Highest starting median salaries','USD');fig,ax=plt.subplots();sns.scatterplot(data=f,x='Mid-Career Median Salary',y='spread',hue='Group',ax=ax);ax.set_title('Mid-career median and percentile spread');chart(fig,out,'potential-and-spread');f.to_csv(out/'cleaned-majors.csv',index=False);groups=f.groupby('Group')[['Starting Median Salary','Mid-Career Median Salary','spread']].mean().round(2)
 return {'input_rows':original,'analyzed_rows':len(f),'excluded_rows':original-len(f),'highest_starting_major':f.loc[f['Starting Median Salary'].idxmax(),'Undergraduate Major'],'highest_midcareer_major':f.loc[f['Mid-Career Median Salary'].idxmax(),'Undergraduate Major'],'lowest_spread_major':f.loc[f.spread.idxmin(),'Undergraduate Major'],'group_means':groups.to_dict('index')}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('csv',nargs='+');p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
 report=analyze(a.csv,out);report['source_sha256']={str(Path(path).name):hashlib.sha256(Path(path).read_bytes()).hexdigest() for path in a.csv};finish(report,out,'User-supplied original course CSV files','Historical observational data. Missing values and filtering are reported explicitly. Results depend on the source snapshot; no causal or current-market conclusions are claimed.');print(json.dumps(report,indent=2,default=str))
