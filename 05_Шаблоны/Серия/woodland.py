from mix import *
from PIL import Image,ImageFile
import json,textwrap,sys,html,urllib.parse
ImageFile.LOAD_TRUNCATED_IMAGES=True
labels=['MultiCam','EMR','M81 Woodland','DPM','MARPAT']
authors={100:'US Army',200:'Chikumaya',201:'Phil Copeland',203:'US Army',204:'Unknown',205:'Unknown',206:'Unknown',213:'Matt Lyman',300:'Grieferus / CC0',301:'Kremlin.ru / CC BY 4.0',302:'Russian MoD / CC BY 4.0',303:'Youri Briand / CC0',305:'Youri Briand / CC0',306:'Youri Briand / CC0',400:'Chris Steffen / USAF',401:'Pete Thibodeau',402:'Virginia National Guard',404:'Adriana Diaz-Brown',500:'Adrian Harlen / Crown / OGL 1.0',501:'Pierre Courtejoie',502:'Thimbleweed / CC BY-SA 3.0',503:'Ldc stl / CC BY-SA 3.0',505:'Spc. Henry',600:'Henrik Clausen',601:'John M. Carrillo',602:'USMC',603:'Stars and Stripes',606:'USMC',700:'Dan Winters',800:'Library and Archives Canada',801:'Government of Canada',920:'GTRus / CC BY-SA 4.0',2:'Tia Nagle / DVIDS',3:'Douglas Lay / DVIDS',4:'Zack Stine / DVIDS',5:'Tim Ortez / DVIDS',6:'Tanner Bernat / DVIDS'}
plans=[
[200,213,200,200,203,201,2,213,2,203,200,204,205,206,200,200],
[300,302,300,306,920,920,301,3,300,302,300,300,306,303,305,300],
[100,402,400,100,400,4,700,700,404,100,100,100,100,100,402,400],
[500,501,500,800,801,800,500,500,501,500,500,502,505,503,502,500],
[602,603,600,601,603,602,600,602,600,606,6,601,6,602,602,600]]
starts=[0,2.8,5.9,11,16.2,19,21.6,24.4,27,30,33,38.2,40.7,43.4,49.6,55,60]
def ts(t):return '0:00:%05.2f'%t if t<60 else '0:01:00.00'
def render(i):
 label=labels[i-2];plan=plans[i-2]
 tr,vo,mu=json.loads(P('data.json').read_text(encoding='utf-8-sig'))[i-2]
 s=P('../english.ass').read_text(encoding='utf8').split('Dialogue:')[0]
 def add(a,b,tag,x):
  nonlocal s
  s+=f'Dialogue: 0,{ts(a)},{ts(b)},A,,0,0,0,,{{{tag}}}{x}\n'
 color=r'\1c&H86EBDB&'
 add(0,60,r'\an7\pos(60,205)\fs33\fsp4\bord2','CAMOUFLAGE FILES    /    0'+str(i))
 add(0,60,r'\an7\pos(55,250)\fs112\fnImpact\shad4'+color,label.upper())
 for j in range(300):add(j/5,(j+1)/5,r'\an7\pos(60,1530)\p1'+color,f'm 0 0 l {3*j+3} 0 {3*j+3} 6 0 6')
 for row in tr:
  a,b,x=row.values()
  x=x.replace('E M R','EMR').replace('D P M','DPM').replace('E R D L','ERDL').replace('M eighty one','M81').replace('Marpat','MARPAT').replace('nineteen eighty one','1981').replace('twenty ten','2010').replace('nineteen seventies','1970s')
  words=x.split();k=min(range(1,len(words)),key=lambda k:abs(len(' '.join(words[:k]))-len(x)/2)-(9 if words[k-1][-1] in '.,?' else 0))
  groups=[words[:k],words[k:]] if len(x)>48 else [words]
  for n,g in enumerate(groups):
   lines=textwrap.wrap(' '.join(g),26)
   add(a+n*(b-a)/len(groups),a+(n+1)*(b-a)/len(groups),r'\move(515,1400,515,1375,0,130)\fnArial\fs62\bord4\shad2\fad(70,40)',(r'\N{'+color+'}').join(lines))
 src=[];vf=[];cred={}
 for j,k in enumerate(plan):
  a,b=starts[j:j+2];n=round((b-a)*30)
  add(a,b,r'\an7\pos(60,135)\fs31\b0\bord2',authors[k])
  if k>10:
   t=html.unescape(P(f'{k}.html').read_text(encoding='utf8'))
   title=re.search('<title>File:(.*?) - Wikimedia Commons',t)[1]
   lic=re.findall('licensetpl_short[^>]*>(.*?)<',t)
   cred[k]=authors[k]+' | '+', '.join(lic)+'\nhttps://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(title.replace(' ','_'))
   file=f'still{k}.png'
   if not P(file).exists():
    im=Image.open(f'{k}.jpg').convert('RGB');im.thumbnail((2800,2400));im.save(file)
   src+=['-i',file]
   pos=[.28,.62,.5,.72,.38,.52,.26,.65,.5,.58,.48,.52,.67,.53,.41,.55][j] if k in [100,200,300,500,600,602,920,502] else {400:.36,402:.60,404:.58,201:.38,800:.42,601:.4,603:.6}.get(k,.5)
   zoom='1.22-on*0.20/'+str(n) if j%2 else '1+on*0.18/'+str(n)
   if j in [3,10,14]:zoom='1.65-on*0.4/'+str(n)
   f=f"scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560:(iw-1440)*{pos}:(ih-2560)/2,zoompan=z='{zoom}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30"
  else:
   cred[k]=authors[k]+' | Public domain\n'+P(f'v{k}.url').read_text()
   begin={2:6 if j==6 else 21,3:11,4:7,5:5,6:26 if j==10 else 43}[k]
   src+=['-ss',str(begin),'-threads','2','-i',f'v{k}.mp4']
   f=f'fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,trim=end_frame={n}'
  vf.append(f'[{j}:v]'+f+',format=yuv420p,setsar=1,setpts=N/(30*TB)[c'+str(j)+']')
 P(f'{i}.ass').write_text(s,encoding='utf8')
 P(f'0{i}_Credits.txt').write_text(label+' | CAMOUFLAGE FILES\nEdited, cropped, animated and captioned. Original synthetic narration and score via Sound. No endorsement implied.\nEdit: CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/\nhttps://creativecommons.org/licenses/by-sa/3.0/\nhttps://creativecommons.org/licenses/by/4.0/\nhttps://creativecommons.org/publicdomain/zero/1.0/\nhttps://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/\n\n'+'\n\n'.join(cred.values()),encoding='utf8')
 vf.append(''.join(f'[c{j}]' for j in range(len(plan)))+f'concat=n={len(plan)}:v=1:a=0,drawbox=y=0:w=iw:h=425:color=black@0.4:t=fill,drawbox=y=1200:w=iw:h=720:color=black@0.48:t=fill,ass={i}.ass[out]')
 print('render',i,flush=True)
 run('-filter_complex_threads',3,*src,'-filter_complex',';'.join(vf),'-map','[out]','-an','-r',30,'-t',60,'-preset','veryfast','-crf',18,f'updated{i}.mp4')
 mix(f'updated{i}.mp4',vo,mu,'0'+str(i)+'_'+label.replace(' ','_')+'_Final.mp4')
for i in sys.argv[1:]:render(int(i))

