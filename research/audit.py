"""Run with Python 3.14, osmium 4.4, shapely 2.2, numpy. Use Geofabrik southern-zone-261213.osm.pbf as argument.
Analysis of mapped paired carriageways, not of physical dividers. Outputs contain OSM data under ODbL."""
import sys,json,math,os
from pathlib import Path
import numpy as np
import shapely as sh
from shapely.geometry import LineString,box
X=111195*math.cos(math.radians(12.97))
def xy(x,y): return (x-77.62)*X,(y-12.97)*111195
def window(a,b,c,d):return box(*xy(a,b),*xy(c,d))
city=window(77.46,12.83,77.78,13.14)
small=window(77.618,12.914,77.628,12.922)
classes=['motorway','trunk','primary','secondary','tertiary']
def analyze(ways,area,filename):
 seg=[]; lengths=[0.,0.,0.];tags=[];ids=[]
 for id,t,pts in ways:
  typ=t['highway']
  if typ not in classes or len(pts)<2: continue
  line=LineString(pts).intersection(area)
  if line.is_empty: continue
  ix=int(typ=='tertiary'); lengths[ix]+=line.length
  ow=t.get('oneway','')
  if ow not in ('yes','1','true','-1') and not (ow=='' and typ=='motorway'): continue
  if ow=='-1':line=sh.reverse(line)
  for a in sh.get_parts(line):
   if a.geom_type!='LineString': continue
   for b,c in zip(a.coords,list(a.coords)[1:]):
    if b==c: continue
    seg.append(LineString([b,c]));tags.append((ix,t.get('layer','0'),t.get('bridge','no')!='no',t.get('tunnel','no')!='no'));ids.append(id)
 g=np.array(seg); L=sh.length(g);t=np.array(tags,dtype=object);i=np.array(ids)
 a=sh.get_coordinates(g).reshape(-1,2,2)
 v=(a[:,1]-a[:,0])/L[:,None]
 # samples spaced at most ten metres, equal weight within each segment
 n=np.ceil(L/10).astype(int);j=np.repeat(np.arange(len(n)),n)
 q=(np.arange(len(j))-np.repeat(np.cumsum(n)-n,n)+.5)/n[j]
 P=sh.points(a[j,0]+(a[j,1]-a[j,0])*q[:,None])
 u,b=sh.STRtree(g).query(P,predicate='dwithin',distance=40)
 h=j[u];dist=sh.distance(P[u],g[b]);dot=(v[h]*v[b]).sum(axis=1)
 use=(i[h]!=i[b])&(dist>=2)&(dot<=-math.cos(math.radians(20)))&(t[h,1:]==t[b,1:]).all(axis=1)
 output=[]
 for include in [False,True]:
  available=(t[j,0]==0)|include
  d=np.full(len(j),np.inf)
  m=use&((t[b,0]==0)|include)
  np.minimum.at(d,u[m],dist[m])
  W=L[j]/n[j]*available
  for r in [15,25,30,40]:
   total=sum(lengths[:1+int(include)]);paired=W[d<=r].sum()
   output.append(dict(through='tertiary' if include else 'secondary',max_spacing_m=r,total_km=round(total/1000,3),oneway_km=round(W.sum()/1000,3),paired_km=round(paired/1000,3),paired_pct=round(100*paired/total,2)))
 print(output,flush=True);Path(filename).write_text(json.dumps(output,indent=2))
if __name__=='__main__':
 import osmium as osm
 def stream():
  fp=osm.FileProcessor(sys.argv[1]).with_locations('sparse_mem_array').with_filter(osm.filter.EntityFilter(osm.osm.WAY)).with_filter(osm.filter.TagFilter(*[('highway',x) for x in classes]))
  for w in fp:
   if not len(w.nodes):continue
   if not any(77.45<=n.lon<=77.79 and 12.82<=n.lat<=13.15 for n in w.nodes):continue
   yield w.id,dict(w.tags),[xy(n.lon,n.lat) for n in w.nodes]
 analyze(stream(),city,'city-results.json')
