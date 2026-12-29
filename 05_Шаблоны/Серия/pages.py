import subprocess as p,concurrent.futures as c
def get(t):
 i,n=t
 p.run(['curl.exe','-fsSL','--max-time','45','https://en.wikipedia.org/wiki/'+n,'-o',str(i)+'.html'])
with c.ThreadPoolExecutor(3) as e:list(e.map(get,enumerate(['MultiCam','EMR_(camouflage)','U.S._Woodland','Disruptive_Pattern_Material','MARPAT'],2)))
