import json,math,sys
sys.setrecursionlimit(100000)
d=json.load(open('/tmp/geo2/mun.json'))
def dp(pts,eps):
    # iterative DP
    n=len(pts)
    if n<3:return pts
    keep=[False]*n;keep[0]=keep[-1]=True;st=[(0,n-1)]
    while st:
        i,j=st.pop();a,b=pts[i],pts[j];dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)
        md,mi=0,-1
        for k in range(i+1,j):
            p=pts[k]
            dist=abs(dy*p[0]-dx*p[1]+b[0]*a[1]-b[1]*a[0])/L if L>1e-9 else math.hypot(p[0]-a[0],p[1]-a[1])
            if dist>md:md,mi=dist,k
        if md>eps:keep[mi]=True;st+=[(i,mi),(mi,j)]
    return [p for p,k in zip(pts,keep) if k]
k=math.cos(math.radians(15));minx,maxy=-74.1,5.3;S=600/(5.3+33.8)
eps=float(sys.argv[1]);out={}
for f in d['features']:
    g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    parts=[]
    for poly in polys:
        pts=[((x-minx)*k*S,(maxy-y)*S) for x,y in poly[0]]
        s=dp(pts,eps)
        if len(s)<4:
            if len(polys)>1:continue
            s=pts[::max(1,len(pts)//4)][:4]
        q=[(round(x*10),round(y*10)) for x,y in s]
        # delta encode
        o=[q[0][0],q[0][1]]
        for i in range(1,len(q)):o+= [q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]]
        parts.append(o)
    out[f['properties']['id']]=parts
s=json.dumps(out,separators=(',',':'));print(len(out),len(s))
open('/tmp/work/munGeo.json','w').write(s)
