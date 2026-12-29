from names import *
import subprocess as sp,concurrent.futures as cf
def get(url,file):return sp.call(['curl.exe','-fsSL','--max-time','150',url,'-o',file])
def vid(arg):
 k,slug=arg
 url='https://www.dvidshub.net/video/'+slug
 if get(url,k+'.html'):return
 t=open(k+'.html',encoding='utf8').read()
 m=re.search(r'https://[^ "<>]+\.mp4',t)
 if m and 'PUBLIC DOMAIN' in t:
  open(k+'.url','w').write(url)
  get(m[0],k+'.mp4')
with cf.ThreadPoolExecutor(3) as e:list(e.map(vid,{'v2':'141122/689th-route-clearance-broll','v5':'41957/iraqi-army-soldiers-and-british-military-transition-team-provide-medical','v6':'884100/b-roll-outdoor-infantry-immersion-trainer-mcb-camp-lejeune','v4':'974225/airborne-training-retro-rollback','v3':'153236/vigilant-eagle-12-communication-exercise'}.items()))
