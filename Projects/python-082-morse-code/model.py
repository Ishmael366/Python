ALPHABET='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
PATTERNS=['.-','-...','-.-.','-..','.','..-.','--.','....','..','.---','-.-','.-..','--','-.','---','.--.','--.-','.-.','...','-','..-','...-','.--','-..-','-.--','--..','-----','.----','..---','...--','....-','.....','-....','--...','---..','----.']
ENCODE=dict(zip(ALPHABET,PATTERNS));DECODE={v:k for k,v in ENCODE.items()}
def encode(text):
 words=text.upper().split();result=[]
 for word in words:
  if any(c not in ENCODE for c in word):raise ValueError('Use English letters, digits and spaces only')
  result.append(' '.join(ENCODE[c] for c in word))
 return ' / '.join(result)
def decode(text):
 result=[]
 for word in text.split('/'):
  parts=word.split()
  if any(p not in DECODE for p in parts):raise ValueError('Unrecognized Morse symbol')
  if parts:result.append(''.join(DECODE[p] for p in parts))
 return ' '.join(result)
