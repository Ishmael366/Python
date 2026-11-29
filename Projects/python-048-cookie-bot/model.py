from decimal import Decimal,InvalidOperation
import re

def amount(text):
 match=re.search(r'([0-9][0-9,.]*)\s*(thousand|million|billion|trillion)?',text.lower())
 if not match:raise ValueError('No numeric amount in label')
 value=Decimal(match[1].replace(',',''));scale={None:1,'thousand':1000,'million':10**6,'billion':10**9,'trillion':10**12}[match[2]];return value*scale
