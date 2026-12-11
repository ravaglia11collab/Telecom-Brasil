"""Histórico de planos móveis (São Paulo) a partir do Wayback Machine.

Etapa 1 (fetch): para cada operadora/segmento/URL, lista os snapshots no CDX do
archive.org e baixa, por trimestre de 2020T1 a 2026T4, o snapshot mais próximo
do meio do trimestre (versão id_, HTML original). Guarda em scripts/out/cache/.
Etapa 2 (text): converte cada HTML em texto limpo (scripts/out/text/) para a
extração e a revisão.

Uso:  python scripts/planos_hist.py fetch
      python scripts/planos_hist.py text
Só biblioteca padrão. Espera entre pedidos para não sobrecarregar o archive.org.
"""
import json, os, re, sys, time, html, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'out')
CACHE = os.path.join(OUT, 'cache')
TEXT = os.path.join(OUT, 'text')

V = 'www.vivo.com.br/para-voce/produtos-e-servicos/para-o-celular/'
T = 'www.tim.com.br/sp/para-voce/planos/'
C = 'www.claro.com.br/celular/'
# (operadora, segmento, [urls em ordem de preferência])
PAGES = [
    ('Vivo', 'Controle', [V + 'vivo-controle/planos-controle', V + 'planos-controle', V + 'vivo-controle']),
    ('Vivo', 'Pós', [V + 'planos-pos-pago', V + 'planos-pos-pago/vivo-pos', V + 'planos-pos-pago/planos-individuais']),
    ('Vivo', 'Pré', [V + 'pre-pago/vivo-pre', V + 'pre-pago']),
    ('TIM', 'Controle', [T + 'controle']),
    ('TIM', 'Pós', [T + 'pos-pago/tim-black', T + 'pos-pago/tim-pos']),
    ('TIM', 'Pré', [T + 'pre-pago']),
    ('Claro', 'Controle', [C + 'controle']),
    ('Claro', 'Pós', [C + 'pos', C + 'plano-pos', C + 'plano-pos-pago']),
    ('Claro', 'Pré', [C + 'planos-pre/prezao', C + 'planos-pre']),
    ('Oi', 'Geral', ['www.oi.com.br/celular']),
    ('Oi', 'Pré', ['www.oi.com.br/celular-pre-pago']),
    ('NuCel', 'Geral', ['nubank.com.br/nu/nucel', 'www.nubank.com.br/nu/nucel']),
]
QUARTERS = [(y, q) for y in range(2020, 2027) for q in range(1, 5)]


def get(url, tries=4, timeout=90):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'telecom-brasil-research/1.0'})
            return urllib.request.urlopen(req, timeout=timeout).read()
        except Exception as e:
            print('  retry', i + 1, e)
            time.sleep(6 * (i + 1))
    return None


def cdx(url):
    q = urllib.parse.urlencode({'url': url, 'from': '2020', 'to': '2026', 'output': 'json', 'fl': 'timestamp,original',
                                'filter': ['statuscode:200', 'mimetype:text/html'], 'collapse': 'timestamp:8'}, doseq=True)
    b = get('https://web.archive.org/cdx/search/cdx?' + q, timeout=180)
    rows = json.loads(b) if b else []
    return [(ts, orig) for ts, orig in rows[1:]]


def mid(y, q):
    m = 3 * q - 1
    return f'{y}{m:02d}15'


def load_index():
    """Junta todos os índices (um por operadora, para poder baixar em paralelo)."""
    idx = {}
    for f in sorted(os.listdir(OUT)) if os.path.isdir(OUT) else []:
        if f.startswith('snapshots') and f.endswith('.json'):
            idx.update(json.load(open(os.path.join(OUT, f), encoding='utf-8')))
    return idx


def fetch(only=None):
    """only = nome da operadora (ex.: TIM) para baixar só ela; rode várias em paralelo."""
    os.makedirs(CACHE, exist_ok=True)
    index_path = os.path.join(OUT, f'snapshots_{only}.json' if only else 'snapshots.json')
    index = {k: v for k, v in load_index().items() if not only or v['op'] == only}
    for op, seg, urls in PAGES:
        if only and op != only:
            continue
        snaps = []
        for u in urls:
            s = cdx(u)
            print(op, seg, u, len(s))
            snaps += s
            time.sleep(2)
        for y, q in QUARTERS:
            key = f'{op}|{seg}|{y}T{q}'
            if key in index:
                continue
            lo, hi = f'{y}{3*q-2:02d}01', f'{y}{3*q:02d}31'
            inq = [s for s in snaps if lo <= s[0][:8] <= hi]
            if not inq:
                continue
            m = int(mid(y, q))
            ts, orig = min(inq, key=lambda s: abs(int(s[0][:8]) - m))
            snap = f'https://web.archive.org/web/{ts}id_/{orig}'
            fn = re.sub(r'[^\w]+', '_', key) + '.html'
            path = os.path.join(CACHE, fn)
            if not os.path.exists(path):
                b = get(snap, tries=3, timeout=45)
                if not b:
                    print('  FAIL', key)
                    continue
                open(path, 'wb').write(b)
                time.sleep(1.5)
            index[key] = {'op': op, 'seg': seg, 'q': f'{y}T{q}', 'ts': ts, 'url': f'https://web.archive.org/web/{ts}/{orig}', 'file': fn}
            print('  ok', key, ts)
            json.dump(index, open(index_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(index, open(index_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


def clean(b):
    if b[:2] == b'\x1f\x8b':  # o Wayback às vezes devolve o HTML original ainda em gzip
        import gzip
        try:
            b = gzip.decompress(b)
        except Exception:
            pass
    t = b.decode('utf-8', 'replace')
    t = re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>', ' ', t)
    t = re.sub(r'(?s)<!--.*?-->', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    t = re.sub(r'\{\{[^}]*\}\}', ' ', t)  # sobras de template ("R$ {{ total }} 44,99")
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'R\$\s*(\d+)\s*,\s*(\d{2})', r'R$ \1,\2', t)  # "R$ 54 ,99" -> "R$ 54,99"
    return t


def text():
    os.makedirs(TEXT, exist_ok=True)
    index = load_index()
    for k, v in index.items():
        t = clean(open(os.path.join(CACHE, v['file']), 'rb').read())
        open(os.path.join(TEXT, v['file'].replace('.html', '.txt')), 'w', encoding='utf-8').write(t)
        v['chars'] = len(t)
        v['prices'] = len(re.findall(r'R\$ \d+,\d{2}', t))
        v['gb'] = len(re.findall(r'\d+\s?GB', t, re.I))
    json.dump(index, open(os.path.join(OUT, 'index_text.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for k, v in sorted(index.items()):
        print(f"{k:28s} {v['ts'][:8]} chars={v['chars']:6d} precos={v['prices']:3d} gb={v['gb']:3d}")


if __name__ == '__main__':
    if sys.argv[1] == 'fetch':
        fetch(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        text()
