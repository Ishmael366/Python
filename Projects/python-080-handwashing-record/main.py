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

TITLE='The Handwashing Record'
def load():
 import pyreadr
 frames=[]
 for name in ['monthly','clinics']:
  data=fetch('https://raw.githubusercontent.com/friendly/HistData/master/data/Handwashing.'+name+'.RData')
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'data.RData';path.write_bytes(data);parsed=pyreadr.read_r(str(path));frames.append(next(iter(parsed.values())))
 return frames
def analyze(frames,out):
 from scipy.stats import ttest_ind
 monthly,clinics=frames;monthly=require(monthly,['date','births','deaths']);clinics=require(clinics,['year','clinic','births','deaths']);monthly['date']=pd.to_datetime(monthly.date);original=len(monthly);monthly=monthly.dropna(subset=['births','deaths']);monthly=monthly[(monthly.births>0)&(monthly.deaths>=0)&(monthly.deaths<=monthly.births)];monthly['rate']=monthly.deaths/monthly.births;monthly['period']=np.where(monthly.date<pd.Timestamp('1847-05-01'),'Before',np.where(monthly.date>=pd.Timestamp('1847-06-01'),'After','Transition'));before=monthly[monthly.period=='Before'];after=monthly[monthly.period=='After'];a=before.rate.to_numpy(dtype=float);b=after.rate.to_numpy(dtype=float)
 if len(a)<2 or len(b)<2:raise ValueError('Need multiple monthly observations before and after the intervention')
 test=ttest_ind(a,b,equal_var=False);rng=np.random.default_rng(42);difference=np.array([rng.choice(b,len(b),replace=True).mean()-rng.choice(a,len(a),replace=True).mean() for _ in range(5000)]);fig,ax=plt.subplots();sns.lineplot(data=monthly,x='date',y='rate',ax=ax);ax.axvline(pd.Timestamp('1847-05-15'),color='#b8733e',linestyle='--');ax.set_title('First clinic monthly deaths per birth');ax.set_ylabel('Monthly death proportion');chart(fig,out,'monthly-mortality');fig,ax=plt.subplots();sns.histplot(data=monthly[monthly.period!='Transition'],x='rate',hue='period',stat='density',common_norm=False,bins=18,element='step',ax=ax);ax.set_title('Monthly mortality distributions');chart(fig,out,'before-and-after-distribution');clinics['rate']=clinics.deaths/clinics.births;fig,ax=plt.subplots();sns.lineplot(data=clinics,x='year',y='rate',hue='clinic',ax=ax);ax.set_title('Annual clinic mortality proportions');chart(fig,out,'clinic-comparison');return {'monthly_input_rows':original,'valid_monthly_rows':len(monthly),'before_months':len(before),'after_months':len(after),'transition_month_excluded':'May 1847','before_weighted_rate':float(before.deaths.sum()/before.births.sum()),'after_weighted_rate':float(after.deaths.sum()/after.births.sum()),'mean_monthly_difference_after_minus_before':float(b.mean()-a.mean()),'bootstrap_95_percent_interval':np.quantile(difference,[.025,.975]).tolist(),'welch_t_statistic':float(test.statistic),'welch_p_value':float(test.pvalue),'method_limits':'Monthly observations may be serially dependent. Bootstrap and Welch calculations are teaching comparisons, not randomized causal estimates. Transcription discrepancies and transferred patients affect historical counts.'}

SOURCE='Semmelweis (1861), transcribed by HistData: https://github.com/friendly/HistData · package GPL-2 or later; historical source tables public domain'
NOTES='Historical observational analysis. May 1847 is excluded as a transition month. Changes in staffing and recordkeeping, transferred patients and serial dependence prevent a simple causal interpretation of the t-test.'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True);data=load();report=analyze(data,out);finish(report,out,SOURCE,NOTES);print(json.dumps(report,indent=2,default=str))
