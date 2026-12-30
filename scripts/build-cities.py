"""
Builds public/astro/places.json from GeoNames (CC BY 4.0, https://www.geonames.org).
Download cities5000.zip and admin1CodesASCII.txt from https://download.geonames.org/export/dump/
into one folder, then: python3 scripts/build-cities.py <folder>
Every place in India with 5,000 people or more, and elsewhere 40,000 or more.
"""
import io, json, sys, zipfile
src = sys.argv[1]
admin = {l.split('\t')[0]: l.split('\t')[1] for l in open(f'{src}/admin1CodesASCII.txt', encoding='utf-8')}
rows = []
with zipfile.ZipFile(f'{src}/cities5000.zip') as z:
    for line in io.TextIOWrapper(z.open('cities5000.txt'), encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        name, ascii_, lat, lon, cc, a1, pop, tz = f[1], f[2], f[4], f[5], f[8], f[10], int(f[14] or 0), f[17]
        if cc != 'IN' and pop < 40000: continue
        rows.append((pop, ascii_ or name, admin.get(f'{cc}.{a1}', ''), cc, round(float(lat), 3), round(float(lon), 3), tz))
rows.sort(reverse=True)
zones, regions, out = [], [], []
def idx(a, v):
    if v not in a: a.append(v)
    return a.index(v)
for pop, name, region, cc, lat, lon, tz in rows:
    out.append([name, idx(regions, f'{region}, {cc}' if region else cc), lat, lon, idx(zones, tz)])
json.dump({'source': 'GeoNames, CC BY 4.0', 'zones': zones, 'regions': regions, 'places': out}, open('public/astro/places.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'places')
