import pandas as pd,json
m=pd.read_csv('/tmp/ana/mma.csv',sep=';',encoding='utf-8-sig',dtype=str)
m=m[m['Serviço']=='Telefonia Móvel'].copy();m['Ano']=m.Ano.astype(int)
m=m[m.Ano==m.Ano.max()]
m['pop']=pd.to_numeric(m.Acessos)/pd.to_numeric(m.Densidade.str.replace(',','.'))*100
pop=m.groupby('Código IBGE')['pop'].max()
print('ano pop',m.Ano.max(),round(pop.sum()/1e6,1))
d=pd.read_csv('/tmp/ana/cob.csv',sep=';',encoding='utf-8-sig',dtype=str)
d['v']=pd.to_numeric(d['% moradores cobertos'].str.replace(',','.'),errors='coerce').fillna(0)
d['snap']=d.Ano+'-'+d['Mês'].str.zfill(2)
d=d[d.Operadora.isin(['VIVO','CLARO','TIM','Todas'])&d.Tecnologia.isin(['4G','5G'])]
d['pop']=d['Código IBGE'].map(pop)
out={}
for (s,o,t),g in d.groupby(['snap','Operadora','Tecnologia']):
    g=g.dropna(subset=['pop'])
    out.setdefault(s,{}).setdefault(o,{})[t]=[round((g.v*g['pop']).sum()/g['pop'].sum(),1),int((g.v>0).sum())]
print(json.dumps(out,indent=0)[:1500])
last=d[d.snap==d.snap.max()]
mun={}
for (c,o,t),v in last.set_index(['Código IBGE','Operadora','Tecnologia']).v.items():
    mun.setdefault(c,{})[o+t]=round(v)
json.dump({'nat':out,'last':d.snap.max(),'mun':mun},open('/tmp/work/cob.json','w'))
