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

TITLE='Nobel Atlas'
def load():
 records=[];offset=0
 while True:
  data=json.loads(fetch('https://api.nobelprize.org/2.1/laureates?limit=1000&offset='+str(offset)));values=data.get('laureates',[])
  if not values:break
  for person in values:
   birth=person.get('birth',{});date=str(birth.get('date',''));year=int(date[:4]) if date[:4].isdigit() else None;country=birth.get('place',{}).get('country',{}).get('en','Unknown')
   for prize in person.get('nobelPrizes',[]):
    award=int(prize['awardYear']);affiliations=prize.get('affiliations',[]);records.append({'id':str(person['id']),'year':award,'category':prize.get('category',{}).get('en','Unknown'),'gender':person.get('gender','Organisation / unspecified'),'birth_country':country,'age':award-year if year is not None else np.nan,'affiliation_country':next((a.get('country',{}).get('en') for a in affiliations if a.get('country',{}).get('en')),'Unknown')})
  offset+=len(values)
  if len(values)<1000:break
 return pd.DataFrame(records).drop_duplicates(['id','year','category'])
def analyze(f,out):
 require(f,['id','year','category','gender','birth_country','age','affiliation_country']);bar(f.category.value_counts(),out,'prize-categories','Award-recipient records by category');fig,ax=plt.subplots();f.gender.value_counts().plot.pie(ax=ax,autopct='%1.1f%%');ax.set_ylabel('');ax.set_title('Recorded gender · award-recipient records');chart(fig,out,'recorded-gender');year=f.groupby('year').size();fig,ax=plt.subplots();year.plot(ax=ax,alpha=.4);year.rolling(10,min_periods=1).mean().plot(ax=ax);ax.set_title('Award-recipient records per year and ten-year mean');ax.set_ylabel('Recipient records');chart(fig,out,'awards-through-time');ages=f.dropna(subset=['age']);fig,ax=plt.subplots();sns.boxplot(data=ages,x='category',y='age',ax=ax);ax.tick_params(axis='x',rotation=35);ax.set_title('Approximate age at award');chart(fig,out,'award-age');birth=f[f.birth_country!='Unknown'].groupby('birth_country').size().reset_index(name='recipient_records');px.choropleth(birth,locations='birth_country',locationmode='country names',color='recipient_records',title='Birth countries, using recorded historical labels').write_html(out/'birth-countries-interactive.html',include_plotlyjs='cdn');aff=f[f.affiliation_country!='Unknown'].groupby(['category','affiliation_country']).size().reset_index(name='records');px.sunburst(aff,path=['category','affiliation_country'],values='records',title='Category and first listed affiliation country').write_html(out/'affiliations-interactive.html',include_plotlyjs='cdn');return {'award_recipient_records':len(f),'distinct_laureate_ids':int(f.id.nunique()),'first_year':int(f.year.min()),'last_year':int(f.year.max()),'records_without_individual_birth_age':int(f.age.isna().sum()),'category_counts':{k:int(v) for k,v in f.category.value_counts().items()},'age_definition':'award year minus birth year, not exact birthday-adjusted age','counting':'One row per laureate, award year and category. Shared prizes have multiple recipients; repeat winners contribute repeated award records.'}

SOURCE='https://api.nobelprize.org/2.1/laureates · Nobel Prize open data, CC0'
NOTES='Official API snapshot. Historical countries and missing affiliations are retained rather than guessed. Award-recipient counts differ from unique people and unique prizes.'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True);data=load();report=analyze(data,out);finish(report,out,SOURCE,NOTES);print(json.dumps(report,indent=2,default=str))
