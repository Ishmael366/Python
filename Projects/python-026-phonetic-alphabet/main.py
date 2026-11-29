from model import spell
def main():
 while True:
  word=input('Word to spell, or quit: ')
  if word.strip().lower()=='quit':return
  try:print(' · '.join(spell(word)))
  except ValueError as e:print(e)
if __name__=='__main__':main()
