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

TITLE='Civic Record'
def load():return pd.read_csv(io.BytesIO(fetch('https://raw.githubusercontent.com/washingtonpost/data-police-shootings/master/v2/fatal-police-shootings-data.csv')))
def analyze(f,out):
 f=require(f,['id','date','age','race','state','body_camera']);original=len(f);f=f.drop_duplicates('id');f['date']=pd.to_datetime(f.date,errors='coerce');f['age']=pd.to_numeric(f.age,errors='coerce');invalid_dates=int(f.date.isna().sum());valid=f.dropna(subset=['date']).copy();valid['year']=valid.date.dt.year;annual=valid.groupby('year').size();bar(annual,out,'annual-records','Recorded fatal police shootings by year');bar(valid.state.fillna('Unknown').value_counts().head(15),out,'state-counts','States with the most recorded shootings');bar(valid.race.fillna('Unknown / not recorded').value_counts(),out,'recorded-race','Recorded race categories, including missing values');fig,ax=plt.subplots();valid.age.dropna().hist(ax=ax,bins=25,color='#376d65');ax.set(title='Recorded ages',xlabel='Age',ylabel='Records');chart(fig,out,'age-distribution');annual.to_csv(out/'annual-record-counts.csv',header=['records']);missing={column:int(f[column].isna().sum()) for column in ['date','age','race','state','body_camera']};return {'input_rows':original,'distinct_incidents':len(f),'invalid_date_rows':invalid_dates,'first_record':str(valid.date.min().date()),'last_record':str(valid.date.max().date()),'missing_values':missing,'body_camera_values':{str(k):int(v) for k,v in f.body_camera.fillna('Unknown').value_counts().items()},'latest_year_partial':int(valid.year.max())>=datetime.now(timezone.utc).year,'scope':'The Washington Post records fatal shootings by on-duty US police officers; this is not all deaths involving police. Raw demographic counts do not measure population-adjusted risk or establish causes.'}

SOURCE='The Washington Post Fatal Force database v2 · https://github.com/washingtonpost/data-police-shootings · CC BY-NC-SA 4.0'
NOTES='Educational, noncommercial derived report under CC BY-NC-SA 4.0. Attribution retained. Original individual names and row-level records are not republished. Data coverage and missingness limit interpretation.'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True);data=load();report=analyze(data,out);finish(report,out,SOURCE,NOTES);print(json.dumps(report,indent=2,default=str))
