import csv,json,sys,collections,shapely
G=sys.argv[1]; OUT=sys.argv[2]
P='mhd_zlin_otrokovice_'
rd=lambda f:csv.DictReader(open(f'{G}/{f}',encoding='utf-8-sig'))
routes={r['route_id']:r for r in rd('routes.txt') if r['route_id'].startswith(P)}
trips={t['trip_id']:t for t in rd('trips.txt') if t['route_id'] in routes}
svc=set(t['service_id'] for t in trips.values())
import datetime
TODAY=datetime.date.today().strftime('%Y%m%d')
cal={c['service_id']:c for c in rd('calendar.txt') if c['service_id'] in svc}
cd=collections.defaultdict(list)
for c in rd('calendar_dates.txt'):
  if c['service_id'] in svc: cd[c['service_id']].append(c)
svc_ids=sorted(s for s in svc if (s in cal and cal[s]['end_date']>=TODAY) or any(x['date']>=TODAY and x['exception_type']=='1' for x in cd[s]))
sidx={s:i for i,s in enumerate(svc_ids)}
DN=['monday','tuesday','wednesday','thursday','friday','saturday','sunday']
services=[]
for s in svc_ids:
  c=cal.get(s); days=sum(1<<i for i,d in enumerate(DN) if c and c[d]=='1')
  services.append([days,c['start_date'] if c else '',c['end_date'] if c else '',[x['date'] for x in cd[s] if x['exception_type']=='1' and x['date']>=TODAY],[x['date'] for x in cd[s] if x['exception_type']=='2' and x['date']>=TODAY]])
trips={k:t for k,t in trips.items() if t['service_id'] in sidx}
st=collections.defaultdict(list)
for r in rd('stop_times.txt'):
  if r['trip_id'] in trips: st[r['trip_id']].append(r)
allstops={s['stop_id']:s for s in rd('stops.txt')}
used={x['stop_id'] for v in st.values() for x in v}
plats=sorted(used); pidx={p:i for i,p in enumerate(plats)}
stations=sorted({allstops[p]['parent_station'] or p for p in plats},key=lambda s:allstops[s]['stop_name'])
stidx={s:i for i,s in enumerate(stations)}
f6=lambda x:round(float(x),6)
STATIONS=[[allstops[s]['stop_name'],f6(allstops[s]['stop_lat']),f6(allstops[s]['stop_lon'])] for s in stations]
PLATS=[[stidx[allstops[p]['parent_station'] or p],f6(allstops[p]['stop_lat']),f6(allstops[p]['stop_lon']),allstops[p].get('platform_code','')] for p in plats]
rids=sorted(routes,key=lambda r:(routes[r]['route_short_name'].isdigit()==False,int(routes[r]['route_short_name']) if routes[r]['route_short_name'].isdigit() else 999))
ridx={r:i for i,r in enumerate(rids)}
ROUTES=[[routes[r]['route_short_name'],int(routes[r]['route_type']),routes[r]['route_long_name'],'#'+(routes[r].get('route_color') or '666666'),'#'+(routes[r].get('route_text_color') or 'FFFFFF')] for r in rids]
need_sh={t['shape_id'] for t in trips.values()}
shp=collections.defaultdict(list)
for r in rd('shapes.txt'):
  if r['shape_id'] in need_sh: shp[r['shape_id']].append((int(r['shape_pt_sequence']),float(r['shape_pt_lat']),float(r['shape_pt_lon']),float(r['shape_dist_traveled'] or 0)))
SH=[];shidx={}
for k,pts in shp.items():
  pts.sort(); ls=shapely.LineString([(p[2],p[1]) for p in pts])
  keep=shapely.simplify(ls,0.00002)
  # keep dist for retained points: map by nearest index
  coords=list(keep.coords); out=[];j=0
  for x,y in coords:
    while j<len(pts) and (abs(pts[j][2]-x)>1e-9 or abs(pts[j][1]-y)>1e-9): j+=1
    out.append([round(y,5),round(x,5),round(pts[j][3],1) if j<len(pts) else round(pts[-1][3],1)])
  shidx[k]=len(SH); SH.append(out)
tm=lambda x:(lambda h,m,s:h*60+m+s/60)(*map(int,x.split(':')))
pats={};heads={};TR=[];TID=[];HD=[]
for tid,t in trips.items():
  s=sorted(st[tid],key=lambda x:int(x['stop_sequence']))
  key=(tuple(pidx[x['stop_id']] for x in s),shidx.get(t['shape_id'],-1),tuple(round(float(x['shape_dist_traveled'] or 0),1) for x in s))
  pi=pats.setdefault(key,len(pats))
  t0=tm(s[0]['departure_time'])
  TR.append([ridx[t['route_id']],sidx[t['service_id']],pi,round(t0,2)]+[round(tm(x['departure_time'])-t0,2) for x in s[1:]])
  TID.append(tid[len(P):]); HD.append(heads.setdefault(t['trip_headsign'],len(heads)))
order=sorted(range(len(TR)),key=lambda i:(TR[i][0],TR[i][3]))
TR=[TR[i] for i in order];TID=[TID[i] for i in order];HD=[HD[i] for i in order]
PAT=[[list(k[0]),k[1],list(k[2])] for k,_ in sorted(pats.items(),key=lambda x:x[1])]
info=next(rd('feed_info.txt'))
json.dump(dict(gen=TODAY,feed=info['feed_version'],services=services,routes=ROUTES,stations=STATIONS,plats=PLATS,shapes=SH,patterns=PAT,trips=TR,tids=TID,heads=[h for h,_ in sorted(heads.items(),key=lambda x:x[1])],hd=HD),open(OUT,'w'),separators=(',',':'),ensure_ascii=False)
print('routes',len(ROUTES),'trips',len(TR),'patterns',len(PAT),'stations',len(STATIONS),'plats',len(PLATS),'shapes',len(SH),'heads',len(heads))
