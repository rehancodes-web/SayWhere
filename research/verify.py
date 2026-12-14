"""Offline map audit, no field or app results. Run from Evidence with Python 3.14, Shapely 2.2."""
import json,csv,itertools,math
from pathlib import Path
from shapely.geometry import shape,Point,box
from shapely.ops import transform
def dig(x,y):
 u=(x-63.5)/36;v=(38.5-y)/36;s=''
 for _ in range(10):
  u*=4;v*=4;s+='FC98J327K456LMPT'[int(v)*4+int(u)];u%=1;v%=1
 return s[:3]+'-'+s[3:6]+'-'+s[6:]
assert dig(77.6224,12.918)=='4P3-JM5-64KJ'
def props(name):return json.loads(Path(name).read_text(encoding='utf8'))['features']
roads={a['properties']['osm_way']:(a['properties'],shape(a['geometry'])) for a in props('Silk-Board.geojson') if 'osm_way' in a['properties']}
rows=[]
for (a,(t,l)),(b,(u,m)) in itertools.combinations(roads.items(),2):
 if 'yes'!=t.get('bridge') and 'yes'!=u.get('bridge'):continue
 if set(t['nodes'])&set(u['nodes']):continue
 if t.get('layer','0')==u.get('layer','0'):continue
 if not l.crosses(m):continue
 i=l.intersection(m)
 for p in i.geoms if i.geom_type=='MultiPoint' else [i]:
  if box(77.618,12.914,77.628,12.922).contains(p):
   rows.append([a,b,t.get('name',''),u.get('name',''),t.get('layer','assumed 0'),u.get('layer','assumed 0'),round(p.y,9),round(p.x,9),dig(p.x,p.y)])
with open('Crossings.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['OSM A','OSM B','A','B','Layer A','Layer B','Latitude','Longitude','DIGIPIN']);w.writerows(rows)
ref=next(r for r in rows if set(r[:2])=={40696221,27555707})
print(len(rows),len(set(r[-1] for r in rows)),ref)
places=props('Bengaluru-Stacked-Roads.geojson')
spots=[x for x in places if x['geometry']['type']=='Point']
print(len(spots),sum(x['properties']['crossings'] for x in spots))
def metric(x,y,z=None):return (x-ref[7])*108380,(y-ref[6])*111195
with open('Sensitivity.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['Assumed range m','Assumed bearing error deg','Lateral shift m','Road ways within shift of crossing'])
 for r in [10,30,50,100]:
  for ang in [5,10,20,30]:
   gap=r*math.sin(math.radians(ang))
   w.writerow([r,ang,round(gap,2),sum(transform(metric,m).distance(Point(0,0))<=gap for t,m in roads.values())])
