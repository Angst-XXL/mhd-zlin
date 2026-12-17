# Malá data pro widget na iPhonu: seznam zastávek a odjezdy z každé zastávky na 3 dny.
# Čte tt.json (z build_idzk.py) a zapisuje do složky w/.
import json, sys, os, datetime, collections
from zoneinfo import ZoneInfo

SRC = sys.argv[1] if len(sys.argv) > 1 else 'tt.json'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'w'
DAYS = 3
TZ = ZoneInfo('Europe/Prague')

T = json.load(open(SRC, encoding='utf-8'))
today = datetime.datetime.now(TZ).date()
dates = [today + datetime.timedelta(days=k) for k in range(DAYS)]

def active(s, d):
  mask, start, end, add, rem = s
  y = d.strftime('%Y%m%d')
  if y in add: return True
  if y in rem: return False
  return bool(start) and start <= y <= end and bool(mask >> d.weekday() & 1)

act = [[active(s, d) for d in dates] for s in T['services']]
plats, pats, routes, heads = T['plats'], T['patterns'], T['routes'], T['heads']
deps = collections.defaultdict(list)  # stanice -> [(epochMin, route, head, platCode)]
for ti, tr in enumerate(T['trips']):
  r, sv, pi, t0 = tr[0], tr[1], tr[2], tr[3]
  offs = [0] + tr[4:]
  stops = pats[pi][0]
  for di, d in enumerate(dates):
    if not act[sv][di]: continue
    mid = datetime.datetime(d.year, d.month, d.day, 12, tzinfo=TZ) - datetime.timedelta(hours=12)
    for k in range(len(stops) - 1):  # na konečné se nenastupuje
      p = stops[k]
      t = mid + datetime.timedelta(minutes=t0 + offs[k])
      deps[plats[p][0]].append((int(t.timestamp() // 60), r, T['hd'][ti], plats[p][3] or ''))

import re, unicodedata
def slug(s):
  s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
  return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
names = {}
for si in sorted(deps):
  b = slug(T['stations'][si][0]); n = b; k = 2
  while n in names.values(): n = f'{b}-{k}'; k += 1
  names[si] = n

os.makedirs(OUT + '/s', exist_ok=True)
for f in os.listdir(OUT + '/s'): os.remove(OUT + '/s/' + f)
for si, lst in deps.items():
  lst.sort()
  rs = sorted({x[1] for x in lst}); hs = sorted({x[2] for x in lst})
  ri = {x: i for i, x in enumerate(rs)}; hi = {x: i for i, x in enumerate(hs)}
  doc = {'name': T['stations'][si][0],
         'r': [[routes[x][0], routes[x][3], routes[x][4]] for x in rs],
         'h': [heads[x] for x in hs],
         'd': [[m, ri[r], hi[h], c] for m, r, h, c in lst]}
  json.dump(doc, open(f'{OUT}/s/{names[si]}.json', 'w', encoding='utf-8'), separators=(',', ':'), ensure_ascii=False)
json.dump({'gen': T['gen'], 'st': [[names[i], s[0], s[1], s[2]] for i, s in enumerate(T['stations']) if i in deps]},
          open(OUT + '/stations.json', 'w', encoding='utf-8'), separators=(',', ':'), ensure_ascii=False)
print('stations', len(deps), 'departures', sum(len(v) for v in deps.values()))
