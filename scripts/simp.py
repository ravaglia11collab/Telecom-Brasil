import json,math,sys
d=json.load(open(sys.argv[1]))
print(d['features'][0]['properties'])
def dp(pts,eps):
    if len(pts)<3: return pts
    a,b=pts[0],pts[-1]
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1e-9
    mi,md=0,0
    for i in range(1,len(pts)-1):
        p=pts[i]; dist=abs(dy*p[0]-dx*p[1]+b[0]*a[1]-b[1]*a[0])/L if L>1e-9 else math.hypot(p[0]-a[0],p[1]-a[1])
        if dist>md: md,mi=dist,i
    if md>eps: return dp(pts[:mi+1],eps)[:-1]+dp(pts[mi:],eps)
    return [a,b]
k=math.cos(math.radians(15))
minx,maxx,miny,maxy=-74.1,-28.6,-33.8,5.3
W=(maxx-minx)*k; H=(maxy-miny); S=600/H
out={}
for f in d['features']:
    sig=f['properties'].get('sigla')
    g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    parts=[];cx=cy=n=0
    for poly in polys:
        ring=poly[0]
        pts=[((x-minx)*k*S,(maxy-y)*S) for x,y in ring]
        s=dp(pts,0.6)
        if len(s)<4: continue
        parts.append('M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in s)+'Z')
        for x,y in s: cx+=x;cy+=y;n+=1
    out[sig]={'d':''.join(parts),'c':[round(cx/n,1),round(cy/n,1)]}
print(round(W*S),600,len(json.dumps(out)))
json.dump(out,open('/tmp/work/uf.json','w'))
