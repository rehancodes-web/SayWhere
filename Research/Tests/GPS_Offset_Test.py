"""Perturb the search centre. Run after Map_Test.py in Research/Tests."""
from Map_Test import *
from math import sin,cos,radians
from collections import Counter
with open('GPS_Offset_Results.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['offset m','radius m','direction deg','pair','target','present','fixed level','guarded'])
 for shift,radius in [(8,10),(18,10),(18,20),(18,30)]:
  fixed=Counter();guarded=Counter();missing=0
  for ix,r in enumerate(rows):
   x,y=xy(r['Longitude'],r['Latitude'])
   dist=[(i,o[0]) for i,o in roads.items() if o[0].distance(Point(x,y))<shift+radius+.01]
   for d in range(0,360,45):
    p=Point(x+shift*cos(radians(d)),y+shift*sin(radians(d)))
    c=[i for i,geom in dist if geom.distance(p)<=radius]
    guard=1 if split(c,1) else None
    if split(c,2):
     diff=[len(result(c,2,i))-len(result(c,1,i)) for i in c]
     if max(diff)<=0 and min(diff)<0:guard=2
    for target in [r['OSM A'],r['OSM B']]:
     missing+=target not in c
     def outcome(k):
      left=result(c,k,target) if k else c
      return ('right' if target in left else 'wrong') if len(left)==1 else 'unresolved'
     a,b=outcome(1),outcome(guard);fixed[a]+=1;guarded[b]+=1
     w.writerow([shift,radius,d,ix+1,target,target in c,a,b])
  print(shift,radius,missing,fixed,guarded)
