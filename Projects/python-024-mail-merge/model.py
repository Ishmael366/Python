from pathlib import Path
import re
def merge(template,names,out):
 if '{{name}}'not in template:raise ValueError('Template must contain {{name}}.')
 out=Path(out);out.mkdir(parents=True,exist_ok=True);written=[]
 for name in names:
  name=name.strip()
  if not name:continue
  slug=re.sub(r'[^A-Za-z0-9_-]+','_',name).strip('_')or'guest';p=out/(slug+'.txt');n=2
  while p.exists():p=out/(slug+'-'+str(n)+'.txt');n+=1
  p.write_text(template.replace('{{name}}',name),encoding='utf-8');written.append(p)
 return written
