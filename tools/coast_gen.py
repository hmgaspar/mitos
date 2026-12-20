# Makes a coastline file for a thread atlas from Natural Earth (npm install world-atlas shapely needed). Edit the gen(...) calls at the bottom.
import json,math,pathlib,sys
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
R=pathlib.Path(__file__).resolve().parent.parent
t=json.load(open('node_modules/world-atlas/land-10m.json'))
sc,tr=t['transform']['scale'],t['transform']['translate'];arcs=[]
for a in t['arcs']:
    x=y=0;o=[]
    for dx,dy in a: x+=dx;y+=dy;o.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
    arcs.append(o)
def ring(ix):
    o=[]
    for i in ix:
        a=arcs[i] if i>=0 else arcs[~i][::-1]
        o+=a if not o else a[1:]
    return o
geoms=t['objects']['land'].get('geometries') or [t['objects']['land']]
def gen(name,W0,E,S0,N,tol,kref):
    K=math.cos(math.radians(kref))*100;polys=[]
    for g in geoms:
        for p in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            rs=[ring(r) for r in p];xs=[a for a,_ in rs[0]];ys=[b for _,b in rs[0]]
            if max(xs)<W0 or min(xs)>E or max(ys)<S0 or min(ys)>N:continue
            if max(xs)-min(xs)>300 and max(ys)-min(ys)<10:continue
            polys.append(Polygon(rs[0],rs[1:]).buffer(0))
    land=unary_union(polys).intersection(box(W0,S0,E,N)).simplify(tol)
    P=lambda lo,la:(round((lo-W0)*K,1),round((N-la)*100,1));d=''
    for q in getattr(land,'geoms',[land]):
        if q.area<tol*tol*6:continue
        for r in [q.exterior,*q.interiors]:
            d+='M'+'L'.join(f'{a:g} {b:g}' for a,b in [P(*c) for c in r.coords][:-1])+'Z'
    w,h=P(E,S0)
    (R/'data/threads'/f'{name}.json').write_text(json.dumps({"width":w,"height":h,"west":W0,"north":N,"k":round(K,4),"land":d,"source":"Natural Earth (public domain)"}))
    print(name,w,h,len(d))
gen('coast-lusiadas',-22,84,-40,48,.06,5)
gen('coast-radivilias',9,43,35,61,.02,48)
