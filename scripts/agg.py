import pandas as pd,glob,json,re
def gm(g,e):
    g=str(g).upper().replace('Ô','O');e=str(e).upper()
    if g=='TELEFONICA':return 'Vivo'
    if g=='TELECOM AMERICAS':return 'Claro'
    if g=='TELECOM ITALIA':return 'TIM'
    if g=='OI':return 'Oi/Nio'
    if 'NIO' in e or g=='NIO' or e=='OI' or e.startswith('OI '): return 'Oi/Nio'
    if g=='BRISANET':return 'Brisanet'
    if g=='UNIFIQUE':return 'Unifique'
    if 'DESKTOP' in e or 'DESKTOP' in g:return 'Desktop'
    if 'STARLINK' in e or 'STARLINK' in g:return 'Starlink'
    if 'ALGAR' in g:return 'Algar'
    return 'Outros'
mov={};mun={};uf={}
for f in sorted(glob.glob('/tmp/ana/mov_20*.csv')):
    d=pd.read_csv(f,sep=';',encoding='utf-8-sig',dtype=str)
    ms=[c for c in d.columns if re.match(r'\d{4}-\d{2}$',c)]
    for c in ms:d[c]=pd.to_numeric(d[c],errors='coerce').fillna(0)
    d['op']=[gm(g,e) for g,e in zip(d['Grupo Econômico'],d['Empresa'])]
    d['m2m']=d['Tipo de Produto'].isin(['M2M','PONTO_DE_SERVICO'])
    d['k']=d['Modalidade de Cobrança'].map({'Pós-pago':'pos','Pré-pago':'pre'})
    p=d[~d.m2m]
    for c in ms:
        r={}
        for (op,k),v in p.groupby(['op','k'])[c].sum().items():r.setdefault(op,{})[k]=int(v)
        for op,v in p[p['Tecnologia Geração']=='5G'].groupby('op')[c].sum().items():r.setdefault(op,{})['g5']=int(v)
        for op,v in d[d.m2m].groupby('op')[c].sum().items():r.setdefault(op,{})['m2m']=int(v)
        mov[c]=r
    print(f,ms[-1],flush=True)
last=ms[-1]
p=d[~d.m2m]
g=p.groupby(['Código IBGE Município','op'])[last].sum()
for (cod,op),v in g.items():
    if v>0: mun.setdefault(cod,{}).setdefault('m',{})[op]=int(v)
for (u,op),v in p.groupby(['UF','op'])[last].sum().items(): uf.setdefault(u,{}).setdefault('m',{})[op]=int(v)
bl={}
for f in sorted(glob.glob('/tmp/ana/bl_20*.csv')):
    d=pd.read_csv(f,sep=';',encoding='utf-8-sig',dtype=str)
    ms=[c for c in d.columns if re.match(r'\d{4}-\d{2}$',c)]
    for c in ms:d[c]=pd.to_numeric(d[c],errors='coerce').fillna(0)
    d['op']=[gm(g,e) for g,e in zip(d['Grupo Econômico'],d['Empresa'])]
    fib=d['Meio de Acesso']=='Fibra'
    for c in ms:
        r={}
        for op,v in d.groupby('op')[c].sum().items():r.setdefault(op,{})['t']=int(v)
        for op,v in d[fib].groupby('op')[c].sum().items():r.setdefault(op,{})['f']=int(v)
        bl[c]=r
    print(f,ms[-1],flush=True)
lastb=ms[-1]
for (cod,op),v in d.groupby(['Código IBGE Município','op'])[lastb].sum().items():
    if v>0: mun.setdefault(cod,{}).setdefault('b',{})[op]=int(v)
for (u,op),v in d.groupby(['UF','op'])[lastb].sum().items(): uf.setdefault(u,{}).setdefault('b',{})[op]=int(v)
names=d.drop_duplicates('Código IBGE Município').set_index('Código IBGE Município')[['Município','UF']]
# top empresa names classified as Outros in BL latest (sanity)
o=d[d.op=='Outros'].groupby('Empresa')[lastb].sum().sort_values(ascending=False).head(15)
print(o)
json.dump({'mov':mov,'bl':bl,'mun':mun,'uf':uf,'lastm':last,'lastb':lastb,'names':{k:[r['Município'],r['UF']] for k,r in names.iterrows()}},open('/tmp/work/anatel.json','w'),ensure_ascii=False)
