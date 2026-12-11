import sys,zipfile,io,urllib.request,ssl,os
class R(io.RawIOBase):
    def __init__(s,u):
        s.u=u;s.p=0
        q=urllib.request.Request(u,method='HEAD');s.n=int(urllib.request.urlopen(q).headers['Content-Length'])
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):
        s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def readinto(s,b):
        if s.p>=s.n:return 0
        e=min(s.n,s.p+len(b))-1
        q=urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{e}'})
        d=urllib.request.urlopen(q).read();b[:len(d)]=d;s.p+=len(d);return len(d)
u=sys.argv[1];z=zipfile.ZipFile(io.BufferedReader(R(u),buffer_size=1<<20))
if len(sys.argv)==2:
    for i in z.infolist():print(i.filename,i.file_size,i.compress_size)
else:
    with z.open(sys.argv[2]) as f, open(sys.argv[3],'wb') as o:
        while True:
            c=f.read(1<<22)
            if not c:break
            o.write(c)
