#!/usr/bin/env python3
import csv,json,sys,re
from pathlib import Path
name=sys.argv[1]
f=Path('results')/f'pit-{name}-summary.json'
if f.exists():
 j=json.loads(f.read_text(encoding='utf8'))
 print(f'PIT {name}: generated={j["generated"]}, killed={j["killed"]}, survived={j["survived"]}, score={j["score_percent"]:.2f}%')
 if name=='B2' and j['score_percent']<85: print('WARNING: below required 85%; inspect docs/survivors-B2.md and add targeted tests, then rerun PIT.')
g=Path('results')/f'jacoco-{name}.csv'
if g.exists():
 with g.open(encoding='utf8',newline='') as h: row=next(csv.DictReader(h))
 for k in ('LINE','BRANCH'):
  missed=int(row[k+'_MISSED']);covered=int(row[k+'_COVERED']);total=covered+missed
  print(f'JaCoCo {k}: {covered}/{total}={100*covered/total:.2f}%')
log=Path('results')/f'pit-{name}.txt'
if log.exists():
 s=log.read_text(encoding='utf8',errors='replace')
 # Strip ANSI to search for PIT console summary
 s=re.sub(r'\x1b\[[0-9;]*m','',s)
 for line in s.splitlines():
  if 'Generated ' in line and 'mutations' in line and 'Killed' in line:
   print('PIT console:',line.strip())
