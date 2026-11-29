import argparse,subprocess,shutil,tempfile,wave,re,os
from pathlib import Path
from pypdf import PdfReader

def extract(path,start=1,end=None,password=None):
 reader=PdfReader(path)
 if reader.is_encrypted and not reader.decrypt(password or ''):raise ValueError('PDF is encrypted; provide the correct password')
 end=end or len(reader.pages)
 if not 1<=start<=end<=len(reader.pages):raise ValueError('Page range is outside the document')
 text='\n\n'.join(re.sub(r'\s+',' ',reader.pages[i].extract_text() or '').strip() for i in range(start-1,end)).strip()
 if not text:raise ValueError('No extractable text found; scanned pages need OCR first')
 if len(text)>500000:raise ValueError('Select fewer pages (maximum 500,000 characters per audio file)')
 return text

def synthesize(text,output,voice='en-us',speed=160,run=subprocess.run,executable=None):
 executable=executable or shutil.which('espeak-ng')
 if not executable:raise ValueError('Install eSpeak NG on your own computer before converting audio')
 if not re.fullmatch(r'[a-zA-Z0-9_+\-]{1,40}',voice) or not 80<=speed<=300:raise ValueError('Invalid voice or speed')
 target=Path(output)
 if target.exists():raise FileExistsError('Choose a new output path')
 with tempfile.TemporaryDirectory() as d:
  temporary=Path(d)/'speech.wav';run([executable,'--stdin','-v',voice,'-s',str(speed),'-w',str(temporary)],input=text,text=True,check=True,timeout=300,capture_output=True)
  with wave.open(str(temporary)) as sound:
   if sound.getnframes()==0:raise ValueError('Speech engine produced empty audio')
  with target.open('xb') as f:f.write(temporary.read_bytes())
 return target
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('pdf');p.add_argument('output');p.add_argument('--start',type=int,default=1);p.add_argument('--end',type=int);p.add_argument('--voice',default='en-us');p.add_argument('--speed',type=int,default=160);p.add_argument('--password-env',default='PDF_PASSWORD');a=p.parse_args();text=extract(a.pdf,a.start,a.end,os.environ.get(a.password_env));synthesize(text,a.output,a.voice,a.speed);print('Saved',a.output)
