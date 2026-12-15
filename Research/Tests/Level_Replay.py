"""Geometric witness-level baseline. No Android code or device observations.
Run in Research/Tests with Python 3.14, Shapely 2.2 and numpy 2.5.
"""
import csv,json,math
from pathlib import Path
from collections import Counter
import numpy as np
import shapely as sh

def xy(lon,lat):
    return (float(lon)-77.623)*108380,(float(lat)-12.918)*111195

def load():
    roads={}
    for f in json.loads(Path('../Silk_Board.geojson').read_text(encoding='utf8'))['features']:
        t=f['properties']
        if 'osm_way' not in t: continue
        geom=sh.LineString([xy(*pt) for pt in f['geometry']['coordinates']])
        level=int(t.get('layer',0))
        roads[str(t['osm_way'])]=(geom,level,t.get('oneway','no'))
    return roads

def predict(path,lines,layers,margin=4):
    if path is None or len(path)<3 or np.linalg.norm(path[0]-path[-1])<15: return None
    costs=sh.distance(lines[:,None],sh.points(path)[None,:]).mean(axis=1)
    order=sorted((min(costs[layers==lev]),lev) for lev in set(layers))
    if len(order)<2 or order[0][0]>12 or order[1][0]-order[0][0]<margin:return None
    return order[0][1]

def main():
    roads=load()
    pairs=list(csv.DictReader(open('../Crossings.csv',encoding='utf-8-sig')))
    output=[]
    for idx,r in enumerate(pairs,1):
        point=sh.Point(xy(r['Longitude'],r['Latitude']))
        nearby=[(g,k) for g,k,_ in roads.values() if g.distance(point)<=75]
        lines,layers=map(np.array,zip(*nearby))
        for target in [r['OSM A'],r['OSM B']]:
            way,level,oneway=roads[target]
            along=way.project(point)
            if oneway=='-1':along=way.length-along;way=sh.reverse(way)
            history=np.array([way.interpolate(along-d).coords[0] for d in (30,20,10,0)]) if along>=30 else None
            for shift in (0,4,8,18):
                for angle in (range(0,360,45) if shift else [0]):
                    offset=shift*np.array([math.cos(math.radians(angle)),math.sin(math.radians(angle))])
                    observed=None if history is None else history+offset
                    for margin in (4,10,16):
                        predicted=predict(observed,lines,layers,margin)
                        status='short approach' if observed is None else 'unsure' if predicted is None else 'correct' if predicted==level else 'wrong'
                        output.append([idx,target,level,shift,angle,margin,predicted,status])
    assert predict(None,None,None) is None
    assert predict(np.zeros((4,2)),None,None) is None
    assert predict(np.ones((2,2)),None,None) is None
    with open('Level_Results.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['pair','target','mapped_layer','shift_m','direction_deg','margin_m','estimate','status']);w.writerows(output)
    for shift in (0,4,8,18):
        for margin in (4,10,16):
            print(shift,margin,Counter(x[-1] for x in output if x[3]==shift and x[5]==margin))
if __name__=='__main__':main()
