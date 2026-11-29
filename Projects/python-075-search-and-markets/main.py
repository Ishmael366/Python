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

TITLE='Search & Signals'
def series(path,date_names,value_names):
 f=read(path);date_col=next((x for x in date_names if x in f),None);value_col=next((x for x in value_names if x in f),None)
 if date_col is None or value_col is None:raise ValueError('Unrecognized time-series columns: '+', '.join(f.columns))
 dates=pd.to_datetime(f[date_col],errors='coerce');values=money(f[value_col]);return pd.Series(values.to_numpy(),index=dates).dropna().groupby(level=0).mean().resample('MS').mean()
def analyze(inputs,out):
 if len(inputs)!=4:raise ValueError('Provide Tesla, Bitcoin daily price, Bitcoin search, and unemployment CSVs in that order')
 pairs=[('Tesla',series(inputs[0],['MONTH','DATE'],['TSLA_WEB_SEARCH']),series(inputs[0],['MONTH','DATE'],['TSLA_USD_CLOSE'])),('Bitcoin',series(inputs[2],['MONTH','DATE'],['BTC_NEWS_SEARCH','BTC_WEB_SEARCH']),series(inputs[1],['DATE','Date'],['CLOSE','Close','BTC_USD_CLOSE'])),('Unemployment',series(inputs[3],['MONTH','DATE'],['UE_BENEFITS_WEB_SEARCH']),series(inputs[3],['MONTH','DATE'],['UNRATE']))];report={}
 for title,left,right in pairs:
  aligned=pd.concat([left.rename('search_interest'),right.rename('observed_value')],axis=1).dropna()
  if len(aligned)<3:raise ValueError(title+': fewer than three overlapping monthly observations')
  fig,ax=plt.subplots();aligned.search_interest.plot(ax=ax,color='#276b63');ax.set_ylabel('Search index');other=ax.twinx();aligned.observed_value.plot(ax=other,color='#b6753b');other.set_ylabel('Price or unemployment rate (source units)');ax.set_title(title+' · aligned monthly series');chart(fig,out,title.lower());aligned.to_csv(out/(title.lower()+'.csv'));correlation=aligned.corr().iloc[0,1];report[title]={'overlap_months':len(aligned),'start':str(aligned.index.min().date()),'end':str(aligned.index.max().date()),'pearson_correlation':float(correlation) if pd.notna(correlation) else None}
 return report

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('csv',nargs='+');p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
 report=analyze(a.csv,out);report['source_sha256']={str(Path(path).name):hashlib.sha256(Path(path).read_bytes()).hexdigest() for path in a.csv};finish(report,out,'User-supplied original course CSV files','Historical observational data. Missing values and filtering are reported explicitly. Results depend on the source snapshot; no causal or current-market conclusions are claimed.');print(json.dumps(report,indent=2,default=str))
