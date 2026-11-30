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

TITLE='App Market'
def analyze(inputs,out):
 f=read(inputs[0]);f.columns=f.columns.str.replace(' ','_');f=f.rename(columns={'Size_MBs':'Size'});f=require(f,['App','Category','Rating','Reviews','Size','Installs','Type','Price','Genres']);original=len(f);f['Rating']=pd.to_numeric(f.Rating,errors='coerce');f['Reviews']=pd.to_numeric(f.Reviews,errors='coerce');f['Price']=money(f.Price);f['Installs']=pd.to_numeric(f.Installs.astype(str).str.replace(r'[+,]','',regex=True),errors='coerce');sizes=f.Size.astype(str);f['Size_MB']=pd.to_numeric(sizes.str.replace(r'[Mk]','',regex=True),errors='coerce')*np.where(sizes.str.endswith('k'),.001,1);f=f.dropna(subset=['App','Category','Reviews','Installs','Price']).sort_values('Reviews').drop_duplicates('App',keep='last');f=f[(f.Reviews>=0)&(f.Installs>=0)&(f.Price>=0)];f.loc[~f.Rating.between(0,5),'Rating']=np.nan
 if f.empty:raise ValueError('No valid app rows')
 for name,fig in [('types',px.pie(f,names='Type',hole=.55,title='Free and paid apps')),('ratings',px.box(f.dropna(subset=['Rating']),x='Type',y='Rating',title='App ratings by payment type')),('price-and-installs',px.scatter(f[f.Price>0],x='Price',y='Installs',color='Category',log_y=True,hover_name='App',title='Paid apps: price and installation lower bound'))]:fig.write_html(out/(name+'-interactive.html'),include_plotlyjs='cdn')
 bar(f.groupby('Category').Installs.sum().nlargest(12),out,'category-installs','Installation lower bounds by category','Sum of lower bounds');genres=f.assign(Genre=f.Genres.str.split(';')).explode('Genre').groupby('Genre').size().sort_values(ascending=False);f.to_csv(out/'cleaned-apps.csv',index=False);return {'input_rows':original,'distinct_valid_apps':len(f),'missing_ratings':int(f.Rating.isna().sum()),'unknown_size_rows':int(f.Size_MB.isna().sum()),'highest_reviewed_apps':f.nlargest(10,'Reviews')[['App','Reviews']].to_dict('records'),'genre_counts':{k:int(v) for k,v in genres.items()}}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('csv',nargs='+');p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
 report=analyze(a.csv,out);report['source_sha256']={str(Path(path).name):hashlib.sha256(Path(path).read_bytes()).hexdigest() for path in a.csv};finish(report,out,'User-supplied original course CSV files','Historical observational data. Missing values and filtering are reported explicitly. Results depend on the source snapshot; no causal or current-market conclusions are claimed.');print(json.dumps(report,indent=2,default=str))
