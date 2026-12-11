import re,html,sys,subprocess
def get(u):
    b=subprocess.run(['curl','-s','-L','-m','45','-A','Mozilla/5.0',u],capture_output=True).stdout
    head=b[:3000].decode('ascii','ignore').lower()
    enc='cp1251' if ('windows-1251' in head or 'cp1251' in head) else 'utf-8'
    return b.decode(enc,'ignore')
def text(s):
    t=re.sub(r'<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>','',s,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
if __name__=='__main__':
    u=sys.argv[1]; s=get(u); t=text(s)
    a=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 3000
    print(len(s)); print(t[a:a+n])
    if len(sys.argv)>4:
        for l in sorted(set(re.findall(r'href="([^"#]+)"',s))):
            if re.search(sys.argv[4],l): print(l)
