import pandas as pd,json
c=['2026-01','2026-10']
a=pd.read_csv('/tmp/ana/bl_2026.csv',sep=';',encoding='utf-8-sig',dtype=str,usecols=['Grupo Econômico','Empresa','UF','Porte da Prestadora','Meio de Acesso']+c)
for x in c:a[x]=pd.to_numeric(a[x],errors='coerce').fillna(0)
a['g']=a['Grupo Econômico'].str.upper().str.replace('Ô','O').str.strip()
a.loc[a.g.isin(['OUTROS','NAN','']),'g']=a['Empresa'].str.upper().str.strip()
big={'TELECOM AMERICAS':'Claro','TELEFONICA':'Vivo','TELECOM ITALIA':'TIM','OI':'Oi/Nio'}
tot=a['2026-10'].sum()
g=a.groupby('g')[c].sum().sort_values('2026-10',ascending=False)
rows=[]
for k,r in g.head(40).iterrows():
    if k in big:continue
    s=a[a.g==k];u=s.groupby('UF')['2026-10'].sum().sort_values(ascending=False)
    fib=s[s['Meio de Acesso']=='Fibra']['2026-10'].sum()/r['2026-10']
    rows.append([k.title(),int(r['2026-10']),int(r['2026-01']),round(fib*100),list(u.index[:3]),int((u>0).sum())])
    if len(rows)==25:break
uf=a.groupby(['UF','Porte da Prestadora'])['2026-10'].sum().unstack().fillna(0)
ufpp={k:round(v*100,1) for k,v in (uf['Pequeno Porte']/uf.sum(axis=1)).items()}
n=int((g['2026-10']>0).sum())
pp=round(a[a['Porte da Prestadora']=='Pequeno Porte']['2026-10'].sum()/tot*100,1)
out={'rows':rows,'ufpp':ufpp,'n':n,'pp':pp,'tot':int(tot),'m':'2026-10'}
json.dump(out,open('/tmp/work/reg.json','w'),ensure_ascii=False)
for r in rows:print(r)
print(n,pp)
