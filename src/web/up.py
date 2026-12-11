import sys,os,json
from tx import *
B='https://chlb.uralplit.ru'
def listing(path,maxpg=30):
    items={}
    for pg in range(1,maxpg+1):
        u=B+path+('' if pg==1 else ('page%d/'%pg))
        s=get(u); t=text(s)
        # product cards: name, article, qty, price ; and links in order
        found=re.findall(r'(\S[^>]{3,160}?) Артикул: (\d+) Кол-во: ([\d\s.,]+?)\s*(\S+?)\.? Ваша цена: ([\d\s]+(?:[.,]\d+)?) ₽ /(\S+?)\.',t)
        links=re.findall(r'href="(https://chlb\.uralplit\.ru'+re.escape(path)+r'[^"#?]+/)"',s)+[B+l for l in re.findall(r'href="('+re.escape(path)+r'[^"#?]+/)"',s)]
        new=0
        for f in found:
            name=f[0].split('Перейти в корзину')[-1].strip()
            if f[1] in items: continue
            items[f[1]]=dict(name=name,art=f[1],qty=f[2].strip(),qunit=f[3],price=f[4].replace(' ',''),unit=f[5]); new+=1
        items.setdefault('_links',{})
        for l in links: items['_links'][l]=1
        if new==0: break
    return items
def link_for(items,name):
    # match slug words
    import unicodedata
    return None
if __name__=='__main__':
    out={}
    for p in sys.argv[1:]:
        it=listing(p); out[p]=it
        print('==',p,len(it)-1)
    json.dump(out,open('up_list.json','w'),ensure_ascii=False)
