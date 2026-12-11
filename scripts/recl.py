import sys,zipfile,io,csv,json,collections
sys.argv=['x','https://www.anatel.gov.br/dadosabertos/paineis_de_dados/consumidor/consumidor_reclamacoes.zip']
exec(open('/tmp/work/rzip.py').read().split("u=sys.argv[1]")[0])
z=zipfile.ZipFile(io.BufferedReader(R(sys.argv[1]),buffer_size=1<<22))
f=io.TextIOWrapper(z.open('consumidor_reclamacoes/reclamacoes_contexto.csv'),encoding='utf-8-sig',errors='replace')
r=csv.reader(f,delimiter=';');h=next(r);ix={k:i for i,k in enumerate(h)}
agg=collections.Counter();ass=collections.Counter();marcas=collections.Counter();serv=collections.Counter();n=0
for row in r:
    if len(row)<len(h):continue
    n+=1
    am=row[ix['AnoMês']]
    if am<'2021-01' or row[ix['TipoAtendimento']]!='Reclamação':continue
    try:q=int(row[ix['SOLICITAÇÕES']])
    except:q=1
    m=row[ix['Marca']];s=row[ix['Serviço']]
    agg[(am,m,s)]+=q;marcas[m]+=q;serv[s]+=q
    if am>='2026-01':ass[(m,s,row[ix['Assunto']])]+=q
json.dump({'agg':[[*k,v] for k,v in agg.items()],'ass':[[*k,v] for k,v in ass.items()],'marcas':marcas.most_common(40),'serv':serv.most_common(30)},open('/tmp/work/recl.json','w'),ensure_ascii=False)
print('rows',n,max(k[0] for k in agg) if agg else None,marcas.most_common(20),serv.most_common(20))
