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

TITLE='Housing Lens'
def analyze(inputs,out):
 from sklearn.model_selection import train_test_split,cross_val_score,KFold
 from sklearn.pipeline import make_pipeline
 from sklearn.impute import SimpleImputer
 from sklearn.preprocessing import StandardScaler
 from sklearn.linear_model import LinearRegression
 from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
 f=read(inputs[0]);f=f.loc[:,~f.columns.astype(str).str.match(r'^Unnamed:')];target=next((x for x in ['PRICE','MEDV','medv','price'] if x in f),None)
 if target is None:raise ValueError('Target column must be PRICE or MEDV')
 f=f.apply(pd.to_numeric,errors='coerce').dropna(subset=[target]);f=f.loc[:,f.notna().any()];x=f.drop(columns=[target]);y=f[target]
 if len(f)<30 or x.empty:raise ValueError('Need at least 30 rows and one numeric predictor')
 train_x,test_x,train_y,test_y=train_test_split(x,y,test_size=.2,random_state=42);model=make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),LinearRegression());cv=cross_val_score(model,train_x,train_y,cv=KFold(5,shuffle=True,random_state=42),scoring='neg_mean_squared_error');model.fit(train_x,train_y);prediction=model.predict(test_x);baseline=np.repeat(train_y.mean(),len(test_y));fig,axes=plt.subplots(1,2,figsize=(12,5));axes[0].scatter(test_y,prediction,alpha=.7);limits=[min(test_y.min(),prediction.min()),max(test_y.max(),prediction.max())];axes[0].plot(limits,limits,color='#b76f34');axes[0].set(xlabel='Actual target',ylabel='Predicted target',title='Held-out predictions');axes[1].scatter(prediction,test_y-prediction,alpha=.7);axes[1].axhline(0,color='#b76f34');axes[1].set(xlabel='Prediction',ylabel='Residual',title='Held-out residuals');chart(fig,out,'held-out-model');pd.DataFrame({'actual':test_y,'predicted':prediction}).to_csv(out/'test-predictions.csv',index_label='source_row');return {'rows':len(f),'features':list(x.columns),'target_column':target,'train_rows':len(train_y),'test_rows':len(test_y),'cross_validation_rmse_mean':float(np.sqrt(-cv).mean()),'test_rmse':float(np.sqrt(mean_squared_error(test_y,prediction))),'baseline_rmse':float(np.sqrt(mean_squared_error(test_y,baseline))),'test_mae':float(mean_absolute_error(test_y,prediction)),'test_r2':float(r2_score(test_y,prediction)),'units':'Original dataset target units; not current market prices','preprocessing':'Imputer/scaler fitted only within training folds; held-out data excluded from fitting'}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('csv',nargs='+');p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
 report=analyze(a.csv,out);report['source_sha256']={str(Path(path).name):hashlib.sha256(Path(path).read_bytes()).hexdigest() for path in a.csv};finish(report,out,'User-supplied original course CSV files','Historical observational data. Missing values and filtering are reported explicitly. Results depend on the source snapshot; no causal or current-market conclusions are claimed.');print(json.dumps(report,indent=2,default=str))
