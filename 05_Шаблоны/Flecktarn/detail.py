import subprocess as sp,pathlib,re,html
from PIL import Image,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
P=pathlib.Path
shots=[(0,64,.45,1.3,1),(2.6,28,.49,1.03,1.18),(5,56,.38,1.7,1),(7.2,22,.76,1,1.08),(9.5,1,.18,1.13,1),(12,0,.48,16,0),(15,64,.49,1,1.13),(18,56,.62,1.35,1),(20,35,.5,1.1,1.26),(23.5,56,.5,1,1.4),(28,35,.48,2.2,2.65),(31,35,.48,2.65,1),(33,56,.55,2,1),(36,1,.62,1.19,1),(39.5,22,.81,1.22,1),(42,0,.41,28,0),(44.4,28,.53,1.25,1),(46.8,0,.52,33,0),(49,200,.45,1.5,1),(52,200,.68,1,1.23),(54.5,35,.48,1.32,1),(56.6,22,.78,1.5,1),(59,56,.5,1,1.12)]
def run(*args):sp.run(['../ffmpeg.exe','-loglevel','error','-n',*args],check=True)
for j,(start,i,x,a,b) in enumerate(shots):
 n=round(((shots[j+1][0] if j+1<len(shots) else 60)-start)*30)
 dest=('detail' if j in (10,11) else 'cut')+'%02d.mp4'%j
 if P(dest).exists():continue
 if i:
  f=f'p{i}.png'
  if not P(f).exists():
   im=Image.open(str(i)+'.jpg').convert('RGB');im.thumbnail((3200,2400));im.save(f)
  vf=f"scale=-2:3840,zoompan=z='{a}+({b-a})*on/{n}':x='iw*{x}-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=2160x3840:fps=30,crop=1215:3840,scale=1080:1920"
  vf=f"scale=-2:3200,crop=1800:3200:(iw-1800)*{x if i==64 and start==28 else max(0,min(1,(x-.19)/.62))}:0,zoompan=z='{a}+({b-a})*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30"
  src=['-i',f]
 else:
  src=['-ss',str(a),'-i','army.mp4']
  vf=f'fps=30,crop=608:1080:iw*{x}-304:0,scale=1080:1920,eq=gamma=1.32'
 run(*src,'-vf',vf+',setsar=1,format=yuv420p','-frames:v',str(n),'-preset','ultrafast','-crf','15',dest)
P('cuts2.txt').write_text(''.join("file '%s%02d.mp4'\n"%('detail' if j in (10,11) else 'cut',j) for j in range(len(shots))))

