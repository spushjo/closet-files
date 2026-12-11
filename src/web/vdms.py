from tx import *
import re,urllib.parse,sys,json
from concurrent.futures import ThreadPoolExecutor
def page(q,p=1):
    u='https://vdm174.ru/search/index.php?q='+urllib.parse.quote(q.encode('cp1251'))+(f'&PAGEN_1={p}' if p>1 else '')
    s=get(u); out=[]
    for blk in s.split('<div class="search-item">')[1:]:
        m=re.search(r'<h4><a href="([^"?]+)[^"]*">(.*?)</a></h4>',blk,re.S)
        if not m: continue
        art=re.search(r'search-preview">.*?\n\s*(\d+)\s*</div>',blk,re.S)
        pr=re.search(r"class='pri'>([\d\s]+)",blk)
        out.append(dict(name=text(m.group(2)).strip(),url='https://vdm174.ru'+m.group(1),art=art.group(1) if art else None,price=pr.group(1).replace(' ','') if pr else None))
    return out
def search(q,pages=2):
    r=[]
    for p in range(1,pages+1): r+=page(q,p)
    return r
if __name__=='__main__':
    qs=sys.argv[1:]
    with ThreadPoolExecutor(8) as ex:
        for q,o in zip(qs,ex.map(search,qs)):
            print('==',q,len(o))
            for x in o:
                if x['price']: print('  ',x['name'][:80],'|',x['art'],'|',x['price'],'|',x['url'])
