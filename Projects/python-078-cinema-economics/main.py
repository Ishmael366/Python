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

TITLE='Cinema Economics'
def analyze(inputs,out):
 from sklearn.model_selection import train_test_split
 from sklearn.linear_model import LinearRegression
 from sklearn.metrics import mean_absolute_error,r2_score
 f=require(read(inputs[0]),['Movie_Title','Release_Date','USD_Production_Budget','USD_Worldwide_Gross','USD_Domestic_Gross']);original=len(f)
 for column in ['USD_Production_Budget','USD_Worldwide_Gross','USD_Domestic_Gross']:f[column]=money(f[column])
 f['released']=pd.to_datetime(f.Release_Date,format='mixed',errors='coerce');f=f.dropna(subset=['released','USD_Production_Budget','USD_Worldwide_Gross']);f=f[(f.USD_Production_Budget>0)&(f.released<=pd.Timestamp.today())&(f.USD_Worldwide_Gross>=0)];zero=int((f.USD_Worldwide_Gross==0).sum());usable=f[f.USD_Worldwide_Gross>0].copy();usable['decade']=(usable.released.dt.year//10)*10
 if len(usable)<10:raise ValueError('Need at least ten released, nonzero-revenue films for held-out regression')
 fig,ax=plt.subplots();sns.scatterplot(data=usable,x='USD_Production_Budget',y='USD_Worldwide_Gross',hue='decade',size='USD_Production_Budget',sizes=(15,180),alpha=.6,ax=ax);ax.set_title('Reported production budget and worldwide gross');chart(fig,out,'budget-and-revenue');train,test=train_test_split(usable,test_size=.25,random_state=42);model=LinearRegression().fit(train[['USD_Production_Budget']],train.USD_Worldwide_Gross);pred=model.predict(test[['USD_Production_Budget']]);fig,ax=plt.subplots();sns.regplot(data=usable[usable.released.dt.year>=1970],x='USD_Production_Budget',y='USD_Worldwide_Gross',scatter_kws={'alpha':.35},ax=ax);ax.set_title('Films from 1970 onwards · descriptive regression');chart(fig,out,'modern-film-regression');usable.to_csv(out/'analyzed-films.csv',index=False);return {'input_rows':original,'released_valid_rows':len(f),'zero_revenue_rows_excluded_from_model':zero,'training_rows':len(train),'test_rows':len(test),'slope':float(model.coef_[0]),'intercept':float(model.intercept_),'test_mae_usd':float(mean_absolute_error(test.USD_Worldwide_Gross,pred)),'test_r2':float(r2_score(test.USD_Worldwide_Gross,pred)),'international_only_films':int(((f.USD_Domestic_Gross==0)&(f.USD_Worldwide_Gross>0)).sum())}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('csv',nargs='+');p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
 report=analyze(a.csv,out);report['source_sha256']={str(Path(path).name):hashlib.sha256(Path(path).read_bytes()).hexdigest() for path in a.csv};finish(report,out,'User-supplied original course CSV files','Historical observational data. Missing values and filtering are reported explicitly. Results depend on the source snapshot; no causal or current-market conclusions are claimed.');print(json.dumps(report,indent=2,default=str))
