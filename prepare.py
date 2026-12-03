import json,csv,sys,pathlib
from shapely.geometry import shape, mapping, Point
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from shapely import make_valid
from shapely.strtree import STRtree
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(__file__).parent/'data'
def load(n): return json.loads((src/n).read_text())['features']
tracts=load('jefferson_county_tracts_health_2023.geojson'); parks=load('parks.geojson'); trails=load('trails.geojson')
shapes=[make_valid(shape(f['geometry'])) for f in tracts]; county=unary_union(shapes)
def layer(fs):
 return [f for f in fs if make_valid(shape(f['geometry'])).intersects(county)]
parks=layer(parks); trails=layer(trails)
pt=STRtree([make_valid(shape(f['geometry'])) for f in parks]); tt=STRtree([make_valid(shape(f['geometry'])) for f in trails])
for f,g in zip(tracts,shapes):
 f['properties']['parks']=len(pt.query(g,predicate='intersects')); f['properties']['trails']=len(tt.query(g,predicate='intersects'))
markers=[]
with open(next(src.glob('Historical*.csv')),encoding='utf-8-sig') as s:
 for r in csv.DictReader(s):
  if r['County'].strip().lower()=='jefferson':
   try: p=Point(float(r['Longitude']),float(r['Latitude']))
   except ValueError: continue
   if county.covers(p): markers.append({'type':'Feature','geometry':mapping(p),'properties':{'name':r['Marker Name']}})
# Use planar projected coordinates in browser; no spherical winding assumptions.
for name,fs in [('tracts',tracts),('parks',parks),('trails',trails),('markers',markers)]:
 (out/(name+'.json')).write_text(json.dumps({'type':'FeatureCollection','features':fs},separators=(',',':')))
print(len(tracts),len(parks),len(trails),len(markers))
for k in ['LPA','OBESITY','DIABETES','DEPRESSION','BPHIGH']:
 groups=[[f['properties'][k] for f in tracts if bool(f['properties']['parks'] or f['properties']['trails'])==b and isinstance(f['properties'].get(k),(int,float))] for b in [True,False]]
 print(k,[(len(g),round(sum(g)/len(g),2),min(g),max(g)) for g in groups])
