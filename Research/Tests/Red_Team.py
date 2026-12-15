"""Run next to Map_Test.py. Counterfactual sensitivity, never observed caller performance."""
import csv,math,collections
from Map_Test import *
samples=[]
questions=[]
robust=[]
for shift,radius in [(8,10),(18,10),(18,20),(18,30)]:
 cases=[]
 missing=[]
 for j,r in enumerate(rows):
  x,y=xy(r['Longitude'],r['Latitude'])
  within=[(i,v[0]) for i,v in roads.items() if v[0].distance(Point(x,y))<=shift+radius+.1]
  for theta in range(0,360,45):
   p=Point(x+shift*math.cos(math.radians(theta)),y+shift*math.sin(math.radians(theta)))
   c=[i for i,g in within if g.distance(p)<=radius]
   guard=1 if split(c,1) else None
   if split(c,2):
    diff=[len(result(c,2,i))-len(result(c,1,i)) for i in c]
    if max(diff)<=0 and min(diff)<0:guard=2
   for t in [r['OSM A'],r['OSM B']]:
    def mark(left):return 'open' if len(left)!=1 else 'hit' if t in left else 'miss'
    def ask(left,k):return result(left,k,t) if k else left
    base=ask(c,1);pick=ask(c,guard)
    possible=split(c,guard) if guard else {}
    wrong=[v for label,v in possible.items() if roads[t][guard] and roads[t][guard]!=label]
    # Reuse the same choices but let the witness abstain on a name.
    missing.append((mark(base), mark(ask(pick if guard != 2 else c,1) if guard==2 else pick),int(bool(split(c,1)))+int(bool(split(base,2))),int(bool(guard))+int(bool(guard==2 and split(c,1) or guard==1 and split(pick,2)))))
    cases.append(dict(pair=j,fixed_count=int(bool(split(c,1)))+int(bool(split(base,2))),adaptive_count=int(bool(guard))+int(bool(guard and len(pick)>1 and split(pick,3-guard))),level=mark(base),name=mark(ask(c,2)),adaptive=mark(pick),both=mark(ask(base,2)),follow=mark(ask(pick,3-guard) if guard and len(pick)>1 else pick),fixed2=int(bool(split(c,1) and split(base,2))),extra=int(bool(guard and len(pick)>1 and split(pick,3-guard))),unknown=mark(c),**{'wrong_possible':any(mark(v)=='miss' for v in wrong),'uses_name':guard==2,'changed':mark(base)!=mark(pick)}))
 questions.append([shift,radius,*[sum(z[k] for z in cases) for k in ['fixed2','extra','fixed_count','adaptive_count']]])
 for j,key in enumerate(['level first','adaptive']):
  count=collections.Counter(row[j] for row in missing)
  robust.append([shift,radius,key,count['hit'],count['miss'],count['open'],sum(row[2+j] for row in missing)])
 for method in ['level','name','adaptive','both','follow','unknown']:
  counts=collections.Counter(z[method] for z in cases)
  samples.append([shift,radius,method,counts['hit'],counts['miss'],counts['open']])
 print(shift,radius,sum(z['fixed2'] for z in cases),sum(z['extra'] for z in cases),samples[-6:],sum(z['wrong_possible'] for z in cases),sum(z['uses_name'] for z in cases),len(set(z['pair'] for z in cases if z['changed'])))
with open('Red_Team_Results.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['shift','radius','strategy','exact','wrong singleton','unresolved']);w.writerows(samples)

with open('Second_Questions.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['shift m','radius m','level first twice','adaptive twice','level first prompts','adaptive prompts']);w.writerows(questions)
with open('Unknown_Names.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['shift m','radius m','order','correct','wrong','unresolved','prompts']);w.writerows(robust)
