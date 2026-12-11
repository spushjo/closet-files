from tx import *
import re, json, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
B = 'https://www.s-b-1.ru'
def parse(s):
    out = []
    for m in re.finditer(r"'PRODUCT':\{'ID':'(\d+)','NAME':'(.*?)','DETAIL_PAGE_URL':'(.*?)'.*?'CAN_BUY':(true|false).*?'MAX_QUANTITY':'([\d.]+)','STEP_QUANTITY':'([\d.]+)'.*?'PRICE':'([\d.]+)'.*?(?:'MEASURE':\{[^}]*?'SYMBOL_RUS':'(.*?)')?", s, re.S):
        out.append(dict(id=m.group(1), name=html.unescape(m.group(2)), url=B + m.group(3), can=m.group(4), qty=m.group(5), step=m.group(6), price=m.group(7)))
    return out
def cat(path, pages=10):
    res = []
    for p in range(1, pages + 1):
        s = get(B + path + (f'?PAGEN_1={p}' if p > 1 else ''))
        r = parse(s)
        if not r or (res and r[0]['id'] == res[0]['id']): break
        res += r
    return res
def search(q):
    s = get(B + '/catalog/?q=' + urllib.parse.quote(q))
    return parse(s)
if __name__ == '__main__':
    for q in sys.argv[1:]:
        r = search(q); print('==', q, len(r))
        for x in r: print('  ', x['name'][:80], '| qty', x['qty'], 'step', x['step'], '|', x['price'], '|', x['url'])
