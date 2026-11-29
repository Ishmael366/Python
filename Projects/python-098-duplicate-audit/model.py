import hashlib
from pathlib import Path

def duplicates(folder):
 root=Path(folder)
 if not root.is_dir():raise ValueError('Choose an existing directory')
 bysize={};errors=[]
 for p in sorted(root.rglob('*')):
  try:
   if p.is_symlink() or not p.is_file():continue
   bysize.setdefault(p.stat().st_size,[]).append(p)
  except OSError as e:errors.append({'path':str(p),'error':str(e)})
 groups=[]
 for candidates in bysize.values():
  if len(candidates)<2:continue
  hashes={}
  for p in candidates:
   try:
    digest=hashlib.sha256()
    with p.open('rb') as f:
     for chunk in iter(lambda:f.read(1024*1024),b''):digest.update(chunk)
    hashes.setdefault(digest.hexdigest(),[]).append(str(p))
   except OSError as e:errors.append({'path':str(p),'error':str(e)})
  groups.extend({'sha256':digest,'files':paths} for digest,paths in hashes.items() if len(paths)>1)
 return {'groups':groups,'errors':errors,'action':'report_only_no_files_modified'}
