from tx import *
import json
B='https://chelyabinsk.skm-mebel.ru'
def prod(path):
    u=B+path if path.startswith('/') else path
    s=get(u); t=text(s)
    h1=re.search(r'<h1[^>]*>(.*?)</h1>',s,flags=re.S)
    name=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',h1.group(1)))).strip() if h1 else ''
    out=dict(url=u,name=name)
    i=t.find(name, t.find('Артикул скопирован')+50) if name else -1
    seg=t[i:i+1500] if i>=0 else t
    m=re.search(r'(В наличии|Нет в наличии|Под заказ|Наличие уточняйте)[^А-Я]{0,40}',seg); out['stock']=m.group(0).strip() if m else None
    m=re.search(r'Розница\s*([\d\s]+[.,]\d+)\s*₽/(\S+)',seg); out['retail']=m.group(1).replace(' ','') if m else None; out['unit']=m.group(2) if m else None
    m=re.search(r'Мелкий опт\s*([\d\s]+[.,]\d+)',seg); out['opt']=m.group(1).replace(' ','') if m else None
    m=re.search(r'Артикул:?\s*(\S+)',seg); out['art']=m.group(1) if m else None
    m=re.search(r'Наличие и доставка Челябинск (.*?) (?:Омск|Екатеринбург|Красноярск|Новосибирск|Иркутск|Тюмень)',t); out['chel']=m.group(1) if m else None
    m=re.search(r'(?:Под заказ|Есть в наличии\s*>?\d*|В наличии|Нет в наличии)\s*((?:\d{1,3} )*\d{1,3}(?:[.,]\d+)?) ₽ /\s?(\S+)',seg)
    if m: out['price']=m.group(1).replace(' ','').replace(',','.'); out['unit']=m.group(2)
    out['seg']=seg[:300]
    return out
if __name__=='__main__':
    for p in sys.argv[1:]: print(json.dumps(prod(p),ensure_ascii=False))

def search(q,pages=3,pat=r'/product/[^"]+'):
    import urllib.parse
    links=[]
    for pg in range(1,pages+1):
        s=get(B+'/search/?q='+urllib.parse.quote_plus(q)+'&PAGEN_1='+str(pg))
        new=[l for l in set(re.findall(r'href="('+pat+')"',s)) if l not in links]
        if not new: break
        links+=new
    return sorted(set(links))
def survey(q,filt=None,pages=3,workers=4):
    import concurrent.futures as cf
    links=search(q,pages)
    if filt: links=[l for l in links if re.search(filt,l)]
    with cf.ThreadPoolExecutor(workers) as ex: res=[r for r in ex.map(prod,links) if r['name']]
    return res
