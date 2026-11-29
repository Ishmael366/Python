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

TITLE='Orbit Ledger'
def load():
 raw=fetch('https://planet4589.org/space/gcat/tsv/derived/launchlog.tsv').decode();lines=raw.splitlines();header=lines[0].lstrip('#');rows=[line for line in lines[1:] if line and not line.startswith('#')];f=pd.read_csv(io.StringIO(header+'\n'+'\n'.join(rows)),sep='\t',dtype=str);f.columns=f.columns.str.strip()
 for column in f:f[column]=f[column].str.strip()
 return f
def analyze(f,out):
 f=require(f,['Launch_Tag','Launch_Date','Launch_Code','LVState','Agency','Launch_Site']);payload_rows=len(f);f=f[f.Launch_Code.str.startswith('O',na=False)].drop_duplicates('Launch_Tag');f['year']=pd.to_numeric(f.Launch_Date.str[:4],errors='coerce');f=f.dropna(subset=['year']);f['year']=f.year.astype(int);annual=f.groupby('year').size();fig,ax=plt.subplots();annual.plot(ax=ax,color='#386f68');ax.set_ylabel('Orbital launch attempts');ax.set_title('Orbital launch attempts by year');chart(fig,out,'orbital-attempts');bar(f.LVState.value_counts().head(12),out,'launch-states','Launch states · original GCAT codes');bar(f.Launch_Site.value_counts().head(12),out,'launch-sites','Launch sites · original GCAT codes');cold=f[f.year.between(1957,1991)];pivot=cold.pivot_table(index='year',columns='LVState',values='Launch_Tag',aggfunc='count',fill_value=0);top=pivot.sum().nlargest(5).index;fig,ax=plt.subplots();pivot[top].plot.area(ax=ax);ax.set_title('Orbital attempts during 1957–1991 by launch-state code');ax.set_ylabel('Attempts');chart(fig,out,'cold-war-launches');annual.to_csv(out/'annual-attempts.csv',header=['attempts']);return {'payload_rows_in_source':payload_rows,'distinct_orbital_attempts':len(f),'first_year':int(f.year.min()),'last_year':int(f.year.max()),'outcome_code_counts':{k:int(v) for k,v in f.Launch_Code.value_counts().items()},'latest_year_partial':int(f.year.max())>=datetime.now(timezone.utc).year,'cost_analysis':'Not provided: GCAT launch log has no consistently measured launch cost column','counting':'Payload rows deduplicated by Launch_Tag after keeping orbital O-prefixed codes. Outcome codes are not collapsed into guessed success/failure groups.'}

SOURCE='Jonathan McDowell, General Catalog of Artificial Space Objects (GCAT), orbital launch log · https://planet4589.org/space/gcat/ · CC BY'
NOTES='Derived analysis of GCAT; original catalogue attribution retained. Historical state/site codes are not automatically converted to present-day countries. Current-year totals are partial.'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True);data=load();report=analyze(data,out);finish(report,out,SOURCE,NOTES);print(json.dumps(report,indent=2,default=str))
