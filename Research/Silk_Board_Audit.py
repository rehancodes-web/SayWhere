from City_Audit import *
items=json.loads(Path('Silk_Board.geojson').read_text(encoding='utf8'))['features']
ways=[(i['properties']['osm_way'],i['properties'],[xy(*p) for p in i['geometry']['coordinates']]) for i in items if i['geometry']['type']=='LineString']
analyze(ways,small,'Silk_Board_Results.json')
