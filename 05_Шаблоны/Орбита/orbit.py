from pathlib import Path
import math,wave,array,random
s="""[Script Info]
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: A,Arial,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def ts(t):return '0:00:%05.2f'%t
def add(a,b,tag,x):
 global s
 s+=f'Dialogue: 0,{ts(a)},{ts(b)},A,,0,0,0,,{{{tag}}}{x}\n'
gold=r'\1c&H73DFFF&'
add(0,12,r'\pos(540,192)\fs33\fsp8'+gold,'ОРБИТА   /   01')
add(0,12,r'\pos(540,1660)\fs27\fsp3\b0','NASA  /  SCIENTIFIC VISUALIZATION STUDIO')
for a,b,x,z in [(0,2,'29,5 СУТОК',128),(2,4.85,'ЛУНА УБЫВАЕТ',94),(4.85,6.95,'НОВОЛУНИЕ',104),(6.95,10.35,'ЛУНА РАСТЁТ',102),(10.35,12,'ПОЛНОЛУНИЕ',100)]:
 add(a,b,rf'\move(540,353,540,318,0,250)\fs{z}\fad(110,110)',x)
add(0,2,r'\pos(540,425)\fs49\fsp4'+gold,'ЗА 12 СЕКУНД')
add(4.85,6.95,r'\pos(540,985)\fs49\fad(350,350)'+gold,r'К нам обращена\Nночная сторона Луны')
for i in range(120):
 a=i/10
 add(a,a+.1,r'\pos(540,1490)\fnConsolas\fs55'+gold,('%04.1f / 29.5'%(29.5*i/119)).replace('.',','))
 for w,c in [(780,r'\1c&H383838&'),(round(780*(i+1)/120),gold)]:
  add(a,a+.1,r'\an7\pos(150,1555)\p1'+c,f'm 0 0 l {w} 0 {w} 6 0 6')
Path('orbit.ass').write_text(s,encoding='utf8')
random.seed(4)
buf=array.array('h')
noise=0
for i in range(48000*12):
 t=i/48000
 noise=.965*noise+.035*random.uniform(-1,1)
 v=noise*(.15+1.6*math.exp(-((t-6.75)/.48)**2))
 u=t%(12/29.5)
 v+=.09*math.sin(9500*u)*math.exp(-130*u)
 for start in (0,2,4.85,6.95,10.35):
  d=t-start
  if 0<=d<1.6:v+=.48*math.sin(310*d+15*(1-math.exp(-32*d)))*math.exp(-4*d)
 buf.append(int(30000*v*min(1,(12-t)*5)))
with wave.open('orbit.wav','wb') as f:
 f.setparams((1,2,48000,0,'NONE',''));f.writeframes(buf.tobytes())
