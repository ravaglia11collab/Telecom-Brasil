import json
a=json.load(open('/tmp/work/anatel.json'))
MO=['Vivo','Claro','TIM','Oi/Nio','Outros']
def mo(op): return op if op in MO else 'Outros'
months=sorted(a['mov'])
mov={'months':months,'ops':MO,'ph':{o:[] for o in MO},'pos':{o:[] for o in MO},'g5':{o:[] for o in MO},'m2m':{o:[] for o in MO}}
for m in months:
    acc={o:{'ph':0,'pos':0,'g5':0,'m2m':0} for o in MO}
    for op,v in a['mov'][m].items():
        t=acc[mo(op)];t['ph']+=v.get('pos',0)+v.get('pre',0);t['pos']+=v.get('pos',0);t['g5']+=v.get('g5',0);t['m2m']+=v.get('m2m',0)
    for o in MO:
        for k in ['ph','pos','g5','m2m']:mov[k][o].append(acc[o][k])
BO=['Claro','Vivo','Oi/Nio','TIM','Brisanet','Desktop','Unifique','Algar','Starlink','Outros']
bm=sorted(a['bl'])
bl={'months':bm,'ops':BO,'t':{o:[] for o in BO},'f':[]}
for m in bm:
    r=a['bl'][m]
    for o in BO: bl['t'][o].append(r.get(o,{}).get('t',0))
    bl['f'].append(sum(v.get('f',0) for v in r.values()))
MM=['Vivo','Claro','TIM','Outros'];BB=['Vivo','Claro','TIM','Oi/Nio','Brisanet','Unifique','Algar','Starlink','Outros']
def arr(d,keys):
    out=[0]*len(keys)
    for op,v in (d or {}).items():
        k=op if op in keys else 'Outros';out[keys.index(k)]+=v
    return out
mun={}
for cod,v in a['mun'].items():
    nm=a['names'].get(cod)
    mun[cod]=[nm[0] if nm else '',nm[1] if nm else '',arr(v.get('m'),MM),arr(v.get('b'),BB)]
uf={u:[arr(v.get('m'),MM),arr(v.get('b'),BB)] for u,v in a['uf'].items()}
json.dump({'lastm':a['lastm'],'lastb':a['lastb'],'mov':mov,'bl':bl,'uf':uf,'MM':MM,'BB':BB},open('/mnt/project-files/site-setor/anatel.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'MM':MM,'BB':BB,'mun':mun},open('/mnt/project-files/site-setor/mun.json','w'),ensure_ascii=False,separators=(',',':'))
# missing names?
miss=[c for c in a['mun'] if c not in a['names']];print('miss',len(miss))
geo=json.load(open('/tmp/work/munGeo.json'));print('nogeo',len([c for c in mun if c not in geo]),'nodata',len([c for c in geo if c not in mun]))
