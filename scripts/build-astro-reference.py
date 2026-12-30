"""
Writes scripts/astro-reference.json: sidereal (Lahiri) positions from Swiss Ephemeris
for dates and places spread over 1940-2040, for scripts/check-astro.mjs to compare against.
Needs `pip install pyswisseph` (only here; nothing of it ships with the site).
"""
import json, random, swisseph as swe
swe.set_sid_mode(swe.SIDM_LAHIRI)
random.seed(7)
BODIES = {'Sun': swe.SUN, 'Moon': swe.MOON, 'Mars': swe.MARS, 'Mercury': swe.MERCURY, 'Jupiter': swe.JUPITER, 'Venus': swe.VENUS, 'Saturn': swe.SATURN, 'Rahu': swe.MEAN_NODE}
FLAGS = swe.FLG_MOSEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED
rows = []
for n in range(400):
    y = 1940 + n % 100; m = random.randint(1, 12); d = random.randint(1, 28); h = random.randint(0, 23); mi = random.randint(0, 59)
    lat = round(random.uniform(-55, 60), 3); lon = round(random.uniform(-180, 180), 3)
    jd = swe.julday(y, m, d, h + mi / 60)
    pos = {k: swe.calc_ut(jd, v, FLAGS)[0] for k, v in BODIES.items()}
    asc = swe.houses_ex(jd, lat, lon, b'W', swe.FLG_SIDEREAL)[1][0]
    rows.append({'at': f'{y}-{m:02d}-{d:02d}T{h:02d}:{mi:02d}:00Z', 'lat': lat, 'lon': lon, 'asc': round(asc, 5),
                 'p': {k: [round(v[0], 5), int(v[3] < 0)] for k, v in pos.items()}})
json.dump(rows, open('scripts/astro-reference.json', 'w'), separators=(',', ':'))
print(len(rows), 'charts')
