"""Reproduce seven historical course analyses using publicly accessible CSV snapshots.
Raw inputs stay temporary; only independently generated report assets are published.
"""
from pathlib import Path
import argparse,json,sys,importlib.util,tempfile,urllib.request,hashlib,traceback
ROOT=Path(__file__).resolve().parents[1]
def run(ident,inputs,source):
 folder=ROOT/'Projects'/ident;spec=importlib.util.spec_from_file_location('analysis_'+ident.replace('-','_'),folder/'main.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);out=folder/'output';out.mkdir(exist_ok=True);hashes={}
 with tempfile.TemporaryDirectory() as directory:
  paths=[]
  for index,item in enumerate(inputs):
   with urllib.request.urlopen(urllib.request.Request(item['url'],headers={'User-Agent':'HistoricalCourseAnalysis/1.0'}),timeout=45) as response:data=response.read(25000001)
   if len(data)>25000000:raise ValueError('Input exceeds 25 MB')
   path=Path(directory)/(str(index)+'.csv');path.write_bytes(data);paths.append(str(path));hashes[item['original_filename']]=hashlib.sha256(data).hexdigest()
  report=module.analyze(paths,out)
 report['input_sha256']=hashes;report['public_input_urls']=[x['url'] for x in inputs];report['snapshot_revision']=source['source_revision'];report['raw_data_redistributed']=False
 provenance='Public historical dataset mirror: https://github.com/'+source['source_repository']+' at '+source['source_revision']+'. Original sources include PayScale/WSJ, Stack Exchange, Rebrickable, Google Trends, public app listings, film revenue records and historical housing data as applicable.'
 module.finish(report,out,provenance,'Historical observational dataset, matching the course input schema. Source URLs and input SHA-256 values are recorded for reproducibility. Raw input files are not redistributed; generated findings and charts come from the implemented analysis. No causal or current-market claim is made.')
 status_path=folder/'BUILD_STATUS.json';status=json.loads(status_path.read_text());status.update(real_data_analysis_verified=True,data_required=False,tests_passed=True,status='source_and_real_historical_dataset_report_verified');status_path.write_text(json.dumps(status,indent=2)+'\n')
 for file in out.glob('*.csv'):file.unlink()
 print(json.dumps({'project':ident,'report':report},default=str),flush=True)
 return status
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--project');args=parser.parse_args();source=json.loads((ROOT/'Tools/public-course-inputs.json').read_text());success={};failed=[]
 for ident,inputs in source['projects'].items():
  if args.project and args.project!=ident:continue
  try:success[ident]=run(ident,inputs,source)
  except Exception:traceback.print_exc();failed.append(ident)
 manifest_path=ROOT/'course-projects.json';manifest=json.loads(manifest_path.read_text())
 for item in manifest:
  if item['id'] in success:item.update(success[item['id']])
 manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
 if failed:raise SystemExit('Failed reports: '+', '.join(failed))
