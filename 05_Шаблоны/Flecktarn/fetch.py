import re,subprocess as sp,concurrent.futures as cf,html
names=dict(enumerate(dict.fromkeys(re.findall('href="/wiki/File:([^"]+)',open('cat.html',encoding='utf8').read()))))
names[200]='Tropentarn.png'
def get(url,file):return sp.call(['curl.exe','-fsSL','--max-time','45',url,'-o',file])
def work(i):
 u='https://commons.wikimedia.org/wiki/File:'+names[i]
 if get(u,str(i)+'.html'):return
 t=open(str(i)+'.html',encoding='utf8').read()
 a=re.search('class="fullImageLink".*?href="(.*?)"',t)
 if a and not get(html.unescape(a[1]),str(i)+'.jpg'):print(i, 'PD' if 'public domain' in t else 'check',flush=True)
with cf.ThreadPoolExecutor(4) as p:list(p.map(work,[28,6,56,35,64,200,1,2,8,22,23,39,65,71,72,73,94,97,4,18,66,85,86,87]))
