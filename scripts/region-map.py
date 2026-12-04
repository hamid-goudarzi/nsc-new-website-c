"""Draws public/assets/lower-mainland.svg, the "Where we work" map, from OpenStreetMap shoreline data (ODbL, credited under the map).
Usage: python scripts/region-map.py osm.json    (needs: pip install shapely)
osm.json is an Overpass "out geom" download of natural=coastline and natural=water (river, lake, reservoir, harbour, lagoon)
for bbox 48.94,-123.40,49.40,-122.50. The bounds below must match BOX in src/components/Region.astro."""
import sys, json, math, os
from collections import Counter
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import polygonize, unary_union, linemerge
from shapely.strtree import STRtree
W, S, E, N = -123.32, 49.0, -122.54, 49.36
K = math.cos(math.radians(49.18)); SC = 1000 / ((E - W) * K)
H = round((N - S) * SC)
xy = lambda g: [((p['lon'] - W) * K * SC, (N - p['lat']) * SC) for p in g if p]
frame = box(0, 0, 1000, H)
els = json.load(open(sys.argv[1], encoding='utf8'))['elements']
coast, water = [], []
for e in els:
    t = e.get('tags', {})
    if t.get('natural') == 'coastline': coast.append(LineString(xy(e['geometry'])))
    elif e['type'] == 'way':
        g = xy(e['geometry'])
        if len(g) > 3: water.append(Polygon(g).buffer(0))
    else:
        ring = lambda r: unary_union(list(polygonize(unary_union([LineString(xy(m['geometry'])) for m in e['members'] if m.get('role') == r and m.get('geometry') and len(m['geometry']) > 1] or [LineString()]))))
        water.append(ring('outer').difference(ring('inner')))
faces = list(polygonize(unary_union(coast + [frame.buffer(30).exterior])))
tree, votes = STRtree(faces), Counter()
for c in coast:                                  # OSM coastlines keep land on the left; y is flipped here, so left is (dy, -dx)
    p = list(c.coords)
    for a, b in zip(p, p[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        if L < .05: continue
        for s in (1, -1):
            q = Point((a[0]+b[0])/2 + s*dy/L*.02, (a[1]+b[1])/2 - s*dx/L*.02)
            for i in tree.query(q, 'within'): votes[int(i)] += s*L
land = unary_union([f for i, f in enumerate(faces) if votes[i] > 0])
land = land.difference(unary_union([w for w in water if w.area > 12])).intersection(frame)
land = land.buffer(.35).buffer(-.35).simplify(.55)
d, n = '', 0
for g in getattr(land, 'geoms', [land]):
    if g.area < 5: continue
    for r in [g.exterior, *[i for i in g.interiors if Polygon(i).area > 400]]:
        c = [(round(x, 1), round(y, 1)) for x, y in r.coords[:-1]]; n += len(c)
        d += 'M' + 'L'.join(f'{x:g} {y:g}' for x, y in c) + 'Z'
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public', 'assets', 'lower-mainland.svg')
open(out, 'w', newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" width="1000" height="{H}"><path fill="#003ea5" d="M0 0H1000V{H}H0z"/><path fill="#0f141d" fill-rule="evenodd" stroke="#4d86ff" stroke-width=".9" stroke-linejoin="round" d="{d}"/></svg>\n')
print(H, n, os.path.getsize(out))
