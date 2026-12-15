import re,csv,statistics,collections
from pathlib import Path
def grade(prefix):
 labels=list(csv.DictReader(open(prefix+'Sign_Labels.csv')))
 readings=list(csv.DictReader(open(prefix+'Sign_Readings.csv',encoding='utf-8-sig')))
 assert [r['id'] for r in readings]==[r['id'] for r in labels]
 totals=collections.defaultdict(collections.Counter)
 with open(prefix+'Sign_Graded.csv','w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['id','group','target','raw','raw exact','after filter','status','ms'])
  for t,r in zip(labels,readings):
   raw=' '.join(r['raw'].upper().split())
   expected=t.get('printed',t.get('expected'))
   good=t['group'] in ('clear','difficult','stress')
   passed=bool(re.fullmatch(r'(GATE|PILLAR|EXIT) [0-9]{1,3}',raw))
   verdict=('correct' if good and raw==expected else 'wrong') if passed else 'abstain'
   d=totals[t['group']];d['n']+=1;d['nonempty']+=bool(raw);d['exact']+=good and raw==expected;d[verdict]+=1
   w.writerow([r['id'],t['group'],expected,raw,int(good and raw==expected),raw if passed else '',verdict,r['ms']])
 print(prefix,dict(totals),statistics.median(float(r['ms']) for r in readings))
if __name__=='__main__':
 grade('');grade('Hard_')
