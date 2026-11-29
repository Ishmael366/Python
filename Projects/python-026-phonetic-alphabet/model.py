WORDS='Alfa Bravo Charlie Delta Echo Foxtrot Golf Hotel India Juliett Kilo Lima Mike November Oscar Papa Quebec Romeo Sierra Tango Uniform Victor Whiskey X-ray Yankee Zulu'.split()
ALPHABET=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ',WORDS))
def spell(text):
 letters=''.join(text.upper().split())
 if not letters or any(c not in ALPHABET for c in letters):raise ValueError('Enter English letters, with optional spaces.')
 return [ALPHABET[c]for c in letters]
