import re,html,json,sys,subprocess
def get(u): return subprocess.run(['curl','-s','-L','-m','40','-A','Mozilla/5.0',u],capture_output=True,text=True,errors='ignore').stdout
def prod(u):
    s=get(u)
    m=None
    for c in re.findall(r'data-data="([^"]*)"',s):
        if 'article' in html.unescape(c)[:60]: m=c; break
    if not m: return dict(url=u, err='no data')
    d=json.loads(html.unescape(m))
    name=re.search(r"'products': \[\{'name': '([^']+)'",s)
    p=d['prices'][0]['base']['value'] if d.get('prices') else None
    return dict(url=u, name=name.group(1) if name else '', article=d.get('article'), price=round(p,2) if p else None, available=d.get('available'), quantity=d.get('quantity'), measure=(d.get('measure') or {}))
if __name__=='__main__':
    for u in sys.argv[1:]: print(json.dumps(prod(u),ensure_ascii=False))
