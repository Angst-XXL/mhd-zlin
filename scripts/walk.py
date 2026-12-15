import pyarrow.parquet as pq,collections,json,math,sys
from shapely import wkb
import shapely
src,dst=sys.argv[1],sys.argv[2]
t=pq.read_table(src).to_pylist()
R=6371000
def hav(a,b):
  la=math.radians((a[1]+b[1])/2);return math.hypot((b[0]-a[0])*math.cos(la),b[1]-a[1])*math.pi/180*R
def plen(cs):return sum(hav(cs[i],cs[i+1]) for i in range(len(cs)-1))
def cut(cs,f0,f1,L):
  # úsek čáry mezi poměry délky f0..f1
  out=[];acc=0;s0,s1=f0*L,f1*L
  for i in range(len(cs)-1):
    a,b=cs[i],cs[i+1];l=hav(a,b)
    if l==0:continue
    for s in (s0,):
      if acc<=s<=acc+l and not out:out.append([a[0]+(b[0]-a[0])*(s-acc)/l,a[1]+(b[1]-a[1])*(s-acc)/l])
    if out and acc+l<s1:out.append(list(b))
    if acc<=s1<=acc+l and out:out.append([a[0]+(b[0]-a[0])*(s1-acc)/l,a[1]+(b[1]-a[1])*(s1-acc)/l]);break
    acc+=l
  return out
def denied(r):
  for a in r['access_restrictions'] or []:
    if a.get('access_type')!='denied':continue
    w=a.get('when') or {}
    if not w:return True
    m=w.get('mode') or []
    if 'foot' in m or (not m and not w.get('using') and not w.get('heading') and not w.get('during')):return True
  return False
nid={};pos={};edges=[];skipped=collections.Counter()
for r in t:
  if r['subtype']!='road' or r['class'] in ('motorway',):continue
  if denied(r):skipped[r['class']]+=1;continue
  g=wkb.loads(r['geometry']);cs=[list(c) for c in g.coords];L=plen(cs)
  cn=sorted(r['connectors'] or [],key=lambda c:c['at'])
  if len(cn)<2:continue
  for a,b in zip(cn,cn[1:]):
    piece=cut(cs,a['at'],b['at'],L)
    if len(piece)<2:continue
    for c,p in ((a,piece[0]),(b,piece[-1])):
      if c['connector_id'] not in nid:nid[c['connector_id']]=len(nid);pos[nid[c['connector_id']]]=p
    edges.append([nid[a['connector_id']],nid[b['connector_id']],piece])
print('skipped',skipped,'nodes',len(nid),'edges',len(edges))
# spojit uzly stupně 2 (zachová geometrii)
adj=collections.defaultdict(list)
for k,e in enumerate(edges):adj[e[0]].append(k);adj[e[1]].append(k)
dead=set()
for n in list(adj):
  ks=[k for k in adj[n] if k not in dead]
  if len(ks)!=2 or ks[0]==ks[1]:continue
  e1,e2=edges[ks[0]],edges[ks[1]]
  g1=e1[2] if e1[1]==n else e1[2][::-1]; s1=e1[0] if e1[1]==n else e1[1]
  g2=e2[2] if e2[0]==n else e2[2][::-1]; t2=e2[1] if e2[0]==n else e2[0]
  if s1==t2:continue
  edges[ks[0]]=[s1,t2,g1+g2[1:]];dead.add(ks[1])
  adj[t2]=[ks[0] if k==ks[1] else k for k in adj[t2]];adj[n]=[]
E2=[e for k,e in enumerate(edges) if k not in dead]
# jen největší souvislá síť (malé ostrůvky by přichytily zastávku nebo polohu mimo síť)
pp={}
def f(x):
  pp.setdefault(x,x)
  while pp[x]!=x:pp[x]=pp[pp[x]];x=pp[x]
  return x
for e in E2:pp[f(e[0])]=f(e[1])
main=collections.Counter(f(e[0]) for e in E2).most_common(1)[0][0]
E2=[e for e in E2 if f(e[0])==main]
used=sorted({e[0] for e in E2}|{e[1] for e in E2});re={o:i for i,o in enumerate(used)}
# výstup: uzly v celých číslech (1e5), hrany [a,b,délka m, souřadnice mezilehlých bodů po zjednodušení jako delty]
N=[[round(pos[o][0]*1e5),round(pos[o][1]*1e5)] for o in used]
E=[]
for a,b,cs in E2:
  ls=shapely.simplify(shapely.LineString(cs),0.00003)
  pts=[[round(x*1e5),round(y*1e5)] for x,y in ls.coords][1:-1]
  d=[];prev=N[re[a]]
  for p in pts:d+= [p[0]-prev[0],p[1]-prev[1]];prev=p
  E.append([re[a],re[b],round(plen(cs))]+([d] if d else []))
json.dump({'n':N,'e':E},open(dst,'w'),separators=(',',':'))
import os;print('graf',len(N),len(E),os.path.getsize(dst))
