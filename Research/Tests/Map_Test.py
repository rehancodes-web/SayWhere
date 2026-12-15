"""Offline decision exercise. Run in Research/Tests with Python 3.14 and Shapely 2.2."""
from shapely.geometry import LineString,Point
from pathlib import Path
import csv,json,statistics
roads={}
def xy(x,y):return (float(x)-77.623)*108380,(float(y)-12.918)*111195
for item in json.loads(Path('../Silk_Board.geojson').read_text(encoding='utf8'))['features']:
 t=item['properties']
 if 'osm_way' not in t:continue
 name=t.get('name','').casefold().strip()
 level='bridge' if t.get('bridge')=='yes' else ('ground' if 'bridge' not in t and 'tunnel' not in t else '')
 roads[str(t['osm_way'])]=(LineString([xy(*p) for p in item['geometry']['coordinates']]),level,name)
def split(c,attr):
 answers=set(roads[i][attr] for i in c)-{''}
 if not 2<=len(answers)<=4:return {}
 return {a:[i for i in c if roads[i][attr] in [a,'']] for a in answers}
def result(c,attr,actual):
 return split(c,attr).get(roads[actual][attr],c)
rows=list(csv.DictReader(open('../Crossings.csv',encoding='utf-8-sig')))
with open('Map_Test_Results.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['crossing','code','target way','radius m','before','fixed level','fixed name','adaptive','question','after unknown','wrong answer can exclude target','guarded','guarded question'])
 for radius in [5,10,20,30]:
  counts=[]
  for ix,r in enumerate(rows):
   p=Point(*xy(r['Longitude'],r['Latitude']))
   c=[i for i in roads if roads[i][0].distance(p)<=radius]
   opt=[(max(map(len,o.values())),k) for k in [1,2] if (o:=split(c,k))]
   best=min(opt)[1] if opt else None
   guard=1 if split(c,1) else None
   if split(c,2):
    diff=[len(result(c,2,i))-len(result(c,1,i)) for i in c]
    if max(diff)<=0 and min(diff)<0:guard=2
   for target in [r['OSM A'],r['OSM B']]:
    assert target in c
    keep=result(c,best,target) if best else c
    assert target in keep
    loss=int(bool(guard and roads[target][guard]))
    safe=result(c,guard,target) if guard else c
    assert target in safe and len(safe)<=len(result(c,1,target))
    metrics=[len(c),len(result(c,1,target)),len(result(c,2,target)),len(keep),len(safe)]
    counts.append(metrics)
    w.writerow([ix+1,r['DIGIPIN'],target,radius,*metrics[:4],{1:'level',2:'name',None:'skip'}[best],len(c),loss,len(safe),{1:'level',2:'name',None:'skip'}[guard]])
  print(radius,[(sum(k),round(statistics.mean(k),2),sum(a==1 for a in k)) for k in zip(*counts)])
