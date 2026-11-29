import unittest,tempfile,wave,shutil
from pathlib import Path
from main import extract,synthesize
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject,NameObject,DictionaryObject
class Behavior(unittest.TestCase):
 def test_actual_pdf_text(self):
  with tempfile.TemporaryDirectory() as d:
   writer=PdfWriter();page=writer.add_blank_page(400,400);font=DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject('/Helvetica')});page[NameObject('/Resources')]=DictionaryObject({NameObject('/Font'):DictionaryObject({NameObject('/F1'):writer._add_object(font)})});stream=DecodedStreamObject();stream.set_data(b'BT /F1 18 Tf 30 300 Td (An original fixture sentence.) Tj ET');page[NameObject('/Contents')]=writer._add_object(stream);path=Path(d)/'fixture.pdf'
   with path.open('wb') as f:writer.write(f)
   self.assertIn('original fixture',extract(path))
   with self.assertRaises(ValueError):extract(path,2)
 @unittest.skipUnless(shutil.which('espeak-ng'),'eSpeak NG is only installed on the remote verification runner')
 def test_actual_offline_wav(self):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'voice.wav';synthesize('A short original test sentence.',path)
   with wave.open(str(path)) as f:self.assertGreater(f.getnframes()/f.getframerate(),1)
   with self.assertRaises(FileExistsError):synthesize('Again',path)
