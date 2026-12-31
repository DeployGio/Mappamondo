#!/usr/bin/env python3
"""Cosa va OGGI dai concorrenti, in un minuto, senza PC e senza chiavi (pagine pubbliche di YouTube).
  python3 concorrenti.py mappe            # oppure: roblox, storie
  python3 concorrenti.py mappe --foto x.png   # in più un foglio coi 3 fotogrammi dei 10 video più forti
Guarda gli ultimi 15 video di ogni canale (con data e views) e gli Shorts trovati con le ricerche; mette in cima chi fa più views AL GIORNO.
"×N" = quante volte la mediana del suo canale. Un canale piccolo con ×20 insegna più di uno grande con ×1. Copiare MAI: si prende la leva, non l'idea."""
import sys, re, json, html, subprocess, statistics as st, datetime as dt, urllib.parse as u
from concurrent.futures import ThreadPoolExecutor as Pool
G = {
 'mappe': (['zynnclipps','Stivalia','Geomappe18','CronoMappe','CartocurioItalia','moodycountries','TerraTumble','Italimetro'],
           ['regioni italiane','mappa italia','la tua regione','se la terra','map animation shorts','countries as characters']),
 'roblox': (['ArmandoStoriess','EnzoBloxIT','PlottyYT','untoldstoriesit','MondoRoblox7','inquestacittahuss','JingBlox67'],
            ['in questa città roblox','roblox storia','in this city roblox','roblox animation story']),
 'storie': ([], ['true story animation','insane true story','he fooled everyone true story','history animation shorts','ww2 spy story']),
}
UA = ['-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36','-H','Accept-Language: it-IT,it','-b','SOCS=CAI']
def get(url, b=False):
    r = subprocess.run(['curl','-sL','-m','30',*UA,url], capture_output=True).stdout; return r if b else r.decode('utf8','ignore')
def num(t):
    m = re.search(r'([\d.,]+)\s*(mila|milion[ei]|Mln)?\s*(?:di )?visualizz', t); 
    return int(float(m[1].replace('.','').replace(',','.')) * {'mila':1e3,None:1}.get(m[2],1e6)) if m else (1000000 if 'un milione' in t else None)
def canale(c):
    m = re.search(r'"externalId":"([^"]+)"', get(f'https://www.youtube.com/@{c}'))
    if not m: return c, []
    x = get('https://www.youtube.com/feeds/videos.xml?channel_id='+m[1]); o = []; ora = dt.datetime.now(dt.timezone.utc)
    for e in x.split('<entry>')[1:]:
        try: d = (ora-dt.datetime.fromisoformat(re.search('<published>(.*?)<',e)[1])).total_seconds()/86400; o.append({'id':re.search('<yt:videoId>(.*?)<',e)[1],'t':html.unescape(re.search('<title>(.*?)<',e)[1]),'v':int(re.search(r'views="(\d+)',e)[1]),'g':d,'c':c})
        except TypeError: pass
    md = st.median([a['v'] for a in o]) if o else 1
    for a in o: a['x'] = a['v']/max(md,1)
    return c, o
def eta(t):
    m = re.search(r'(\d+|un|una)\s+(minut|or|giorn|settiman|mes|ann)\w*\s+fa', t)
    return (1 if m[1] in('un','una') else int(m[1]))*{'minut':1/1440,'or':1/24,'giorn':1,'settiman':7,'mes':30,'ann':365}[m[2]] if m else None
def ricerca(q):
    h = get('https://www.youtube.com/results?search_query='+u.quote(q)+'&sp=EgIYAQ%253D%253D'); m = re.search(r'var ytInitialData = (\{.*?\});</script>', h); o = []
    def w(x):
        if isinstance(x, dict):
            s = x.get('shortsLockupViewModel')
            if s:
                t = s.get('accessibilityText',''); i = re.search(r'"videoId": ?"([\w-]{11})"', json.dumps(s)); v = num(t); g = eta(t)
                if i and v and g is not None: o.append({'id':i[1],'t':re.split(r', [\d.,]+ ?(?:mila|milion|visual)', t)[0],'v':v,'g':g,'c':'ricerca: '+q,'x':0})
            for y in x.values(): w(y)
        elif isinstance(x, list):
            for y in x: w(y)
    if m: w(json.loads(m[1]))
    return o
def main():
    k = sys.argv[1] if len(sys.argv) > 1 else 'mappe'; C, Q = G[k]
    with Pool(6) as p: A = list(p.map(canale, C)); B = list(p.map(ricerca, Q))
    for c, o in A: print(f"{c:22s}", 'non letto' if not o else f"mediana {int(st.median([a['v'] for a in o])):>8,} | migliore {max(a['v'] for a in o):>9,} | {len(o)/max(max(a['g'] for a in o),.5):.1f} video al giorno")
    T = {}
    for a in [y for _, o in A for y in o] + [y for o in B for y in o]:
        if a['g'] <= 14 and a['v'] >= 3000: T.setdefault(a['id'], a)
    R = sorted(T.values(), key=lambda a: -a['v']/max(a['g'], .5))[:25]; print('\nPIÙ FORTI ORA (ultimi 14 giorni)')
    for a in R: print(f"{int(a['v']/max(a['g'],.5)):>8,}/giorno {a['v']:>9,} {a['g']:4.1f} gg {'×%.0f'%a['x'] if a['x'] else '   '} {a['t'][:75]} | {a['c']} | https://youtube.com/shorts/{a['id']}")
    if '--foto' in sys.argv:
        from PIL import Image, ImageDraw; import io
        W = Image.new('RGB', (10*182, 3*322+22)); d = ImageDraw.Draw(W)
        for i, a in enumerate(R[:10]):
            d.text((i*182+3, 4), f"{i+1}. {a['v']//1000}k {a['c'][:16]}", fill='white')
            for y in range(3):
                for n in (f'oar{y+1}', *(('frame0', 'hqdefault') if y == 0 else ())):   # certi Shorts non hanno i fotogrammi oar: si ripiega
                    try: q = Image.open(io.BytesIO(get(f"https://i.ytimg.com/vi/{a['id']}/{n}.jpg", True))).convert('RGB')
                    except Exception: continue
                    q.thumbnail((180, 320)); W.paste(q, (i*182, 22+y*322)); break
        f = sys.argv[sys.argv.index('--foto')+1]; W.save(f); print('foglio:', f)
main()
