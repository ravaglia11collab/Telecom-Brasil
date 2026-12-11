import pandas as pd,glob,re,json,collections
res=collections.defaultdict(dict)
for f in sorted(glob.glob('/tmp/ana/mov_20*.csv')):
    d=pd.read_csv(f,sep=';',encoding='utf-8-sig',dtype=str)
    g=d['Grupo Econômico'].str.upper().str.replace('Ô','O')
    d=d[~g.isin(['TELEFONICA','TELECOM AMERICAS','TELECOM ITALIA','OI'])]
    ms=[c for c in d.columns if re.match(r'\d{4}-\d{2}$',c)]
    for c in ms:d[c]=pd.to_numeric(d[c],errors='coerce').fillna(0)
    d['k']=d['Tipo de Produto'].isin(['M2M','PONTO_DE_SERVICO']).map({True:'m2m',False:'ph'})
    for c in ms:
        for (e,k),v in d.groupby(['Empresa','k'])[c].sum().items():
            if v>0: res[e].setdefault(k,{})[c]=int(v)
    print(f,flush=True)
json.dump(res,open('/tmp/work/mvno.json','w'),ensure_ascii=False)
