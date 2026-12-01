import re,html,json,subprocess,concurrent.futures as cf
d=json.load(open('data/tools.json'))
def get(t):
    u=t['source_url']
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0 (X11; Linux x86_64) Chrome/124','-w','\n%{http_code} %{url_effective}',u],capture_output=True,text=True,errors='ignore').stdout
    body,code=r.rsplit('\n',1)
    x=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',body);x=html.unescape(re.sub(r'<[^>]+>',' ',x))
    nums=set(re.findall(r'\$\s?(\d[\d,]*(?:\.\d+)?)',x))
    mine=set(re.findall(r'\$\s?(\d[\d,]*(?:\.\d+)?)',t['pricing']))
    miss=sorted(m for m in mine if m not in nums)
    return t['name'],code,miss,t['pricing'][:90]
with cf.ThreadPoolExecutor(12) as ex: res=list(ex.map(get,d))
for n,c,m,p in res:
    if not c.startswith('200') or m: print(n,'|',c,'| missing',m,'|',p)
