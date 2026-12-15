"""Replay the existing question rule at three previously unused map anchors.
Python 3.10+ and Shapely 2. No network access. © OpenStreetMap contributors, ODbL 1.0.
"""
import csv
import json
import math
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path
from shapely.geometry import LineString, Point, box
from Radius_Check import order, keep, usable, xy

HERE = Path(__file__).resolve().parent
MAP = HERE / 'Transfer_Roads.geojson'
TYPES = {'motorway','trunk','primary','secondary','tertiary','residential',
         'unclassified','living','service'}


def anchors():
    city = json.loads((HERE.parent / 'Bengaluru_Stacked_Roads.geojson').read_text(encoding='utf8'))
    candidates = [f for f in city['features'] if f['geometry']['type'] == 'Point'
                  and f['properties']['id'] != 'S26']
    candidates.sort(key=lambda f: -f['properties']['crossings'])
    return {f['properties']['id']: f['geometry']['coordinates'] for f in candidates[:3]}


def extract(source):
    # Keep only the metadata used in the audit. Never publish the raw API response.
    features = []
    for site, (x, y) in anchors().items():
        data = json.loads((source / (site + '.json')).read_text(encoding='utf8'))
        for key, expected in zip(('minlon','minlat','maxlon','maxlat'),
                                 (x-.004,y-.004,x+.004,y+.004)):
            assert abs(data['bounds'][key]-expected) < 1e-7
        nodes = {item['id']: [item['lon'],item['lat']] for item in data['elements']
                 if item['type']=='node'}
        for item in data['elements']:
            tags = item.get('tags',{})
            if item['type']!='way' or tags.get('highway','').split('_')[0] not in TYPES:
                continue
            props = {k: tags[k] for k in ('layer','bridge','tunnel','name','highway') if k in tags}
            props.update(site=site,way=str(item['id']),nodes=item['nodes'])
            geom = dict(type='LineString',coordinates=[nodes[n] for n in item['nodes']])
            features.append(dict(type='Feature',properties=props,geometry=geom))
    out = dict(type='FeatureCollection', attribution='© OpenStreetMap contributors, ODbL 1.0',
               source='https://www.openstreetmap.org/copyright',features=features)
    MAP.write_text(json.dumps(out, ensure_ascii=False, separators=(',',':'))+'\n',encoding='utf8')


def study_area(site, x, y, data):
    ways = {f['properties']['way']: f for f in data if f['properties']['site']==site}
    lines = {i:LineString([xy(*p) for p in f['geometry']['coordinates']])
             for i,f in ways.items()}
    attrs, tags = {}, {}
    for i, f in ways.items():
        t = tags[i] = f['properties']
        level = 'bridge' if t.get('bridge')=='yes' else (
            'ground' if 'bridge' not in t and 'tunnel' not in t else '')
        attrs[i] = level,t.get('name','').casefold().strip()
    # Leave over 100 metres of padding between test centres and the extract boundary.
    inner = box(*xy(x-.003,y-.003),*xy(x+.003,y+.003))
    pairs = []
    for a,b in combinations(sorted(ways),2):
        u,v = tags[a],tags[b]
        if 'yes' not in (u.get('bridge'),v.get('bridge')): continue
        if u.get('layer','0')==v.get('layer','0') or set(u['nodes']).intersection(v['nodes']): continue
        if not lines[a].crosses(lines[b]): continue
        cross = lines[a].intersection(lines[b])
        for p in getattr(cross,'geoms',[cross]):
            if p.geom_type=='Point' and inner.contains(p):
                pairs.append((a,b,p))
    return pairs,lines,attrs,tags


def ask(pool, attrs, target, strategy, unknown):
    prompts = 0
    first = None
    keys = [0,1] if strategy=='fixed' else order(pool,attrs)
    for k in keys:
        if not usable(pool,k,attrs): continue
        answer = '' if k==1 and unknown else attrs[target][k]
        if answer not in {attrs[i][k] for i in pool}: answer = ''
        pool = keep(pool,k,answer,attrs)
        prompts += 1
        if prompts == 1:
            first = pool
    def score(ids):
        return 'open' if len(ids)!=1 else ('exact' if ids[0]==target else 'wrong')
    return prompts, score(first if first is not None else pool), score(pool)


def main():
    data = json.loads(MAP.read_text(encoding='utf8'))['features']
    result = []
    for site, (x,y) in anchors().items():
        pairs,lines,attrs,tags = study_area(site,x,y,data)
        assumed = sum('layer' not in tags[a] or 'layer' not in tags[b] for a,b,_ in pairs)
        for shift in (8,18):
            records = []
            for a,b,pt in pairs:
                nearby = {i:l for i,l in lines.items() if l.distance(pt)<=shift+10.1}
                for angle in range(0,360,45):
                    t = math.radians(angle)
                    pin = Point(pt.x + shift*math.cos(t),pt.y + shift*math.sin(t))
                    pool = [i for i,l in nearby.items() if l.distance(pin)<=10]
                    for target in (a,b):
                        records.append((pool,target))
            for unknown in (False,True):
                for method in ('fixed','adaptive'):
                    stats = Counter()
                    for pool,target in records:
                        prompts, first, last = ask(pool,attrs,target,method,unknown)
                        stats['first '+first]+=1
                        stats[last]+=1
                        stats['second']+=prompts==2
                        stats['questions']+=prompts
                    assert sum(stats[k] for k in ('exact','wrong','open'))==len(records)
                    result.append([site,len(lines),len(pairs),assumed,shift,
                                   'names unknown' if unknown else 'ideal',method,len(records),
                                   *[stats[k] for k in ('first exact','first wrong','exact','wrong','open','second','questions')]])
    with (HERE/'Transfer.csv').open('w',newline='',encoding='utf8') as out:
        w=csv.writer(out)
        w.writerow(['site','ways','pairs','assumed_ground','shift_m','answers','strategy','trials',
                    'first_exact','first_wrong','final_exact','final_wrong','open','second_prompts','total_prompts'])
        w.writerows(result)


if __name__=='__main__':
    if len(sys.argv)==2:
        extract(Path(sys.argv[1]))
    main()
