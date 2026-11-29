import re

def matches(day_label,time_label,days=('tue','thu'),target='18:00'):
 label=day_label.lower();matched=any(re.search(r'\b'+{'tue':'tue(?:sday)?','thu':'thu(?:rsday)?'}.get(day,re.escape(day))+r'\b',label) for day in days)
 if not matched:return False
 m=re.search(r'(\d{1,2}):(\d{2})\s*(AM|PM)?',time_label.upper())
 if not m:return False
 hour,minute=int(m[1]),int(m[2]);suffix=m[3]
 if suffix:hour=hour%12+(12 if suffix=='PM' else 0)
 return f'{hour:02}:{minute:02}'==target
