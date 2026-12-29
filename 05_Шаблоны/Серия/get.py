from names import *
import subprocess as sp,time,concurrent.futures as cf
def get(url,file):return sp.call(['curl.exe','-fsSL','--max-time','60',url,'-o',file])
get('https://en.wikipedia.org/wiki/EMR_camouflage','3.html')
def work(pair):
 i,j=pair
 if j>=len(names(i)):return
 k=f'{i}{j:02}'
 url='https://commons.wikimedia.org/wiki/File:'+u.quote(names(i)[j])
 if get(url,k+'.html'):return
 t=html.unescape(open(k+'.html',encoding='utf8').read())
 a=re.search('class="fullImageLink".*?href="(.*?)"',t)
 if a:
  time.sleep(2)
  get(a[1],k+'.jpg')
with cf.ThreadPoolExecutor(2) as e:list(e.map(work,[(i,j) for j in [0,1,2,3,4,5,6,7,8,13] for i in [2,3,4,5,6] if j in {2:[0,1,3,4,5,6,13],3:range(8),4:[0,1,2,4],5:[0,1,2,3,5],6:[0,1,2,3,4,6,8]}[i]]))
