from mix import *
import shutil,zipfile
old=P('EMR_Voice')
new=P('Series_01-05')
new.mkdir()
for f in old.iterdir():
 if not f.name.startswith('06'):shutil.copy2(f,new/f.name)
shutil.copy2(old/'06_Credits.txt',new/'05_Credits.txt')
s=P('build.py').read_text(encoding='utf-8-sig').split(" P(f'{i}.ass')")[0].replace("FILES    /    0'+str(i)","FILES    /    05'")
exec(s+"""
 P('marpat05.ass').write_text(s,encoding='utf8')
 vf.append(''.join(f'[c{j}]' for j in range(len(plan)))+f"concat=n={len(plan)}:v=1:a=0,drawbox=y=0:w=iw:h=425:color=black@0.4:t=fill,drawbox=y=1200:w=iw:h=720:color=black@0.48:t=fill,ass=marpat05.ass,drawbox=y=425:w=iw:h=775:color=black@0.59:t=fill:enable='between(t,49.6,54.95)'[bg];[16:v]scale=540:-1,format=rgba[logo];[bg][logo]overlay=(W-w)/2:505:enable='between(t,49.6,54.95)'[out]")
 run('-filter_complex_threads',3,*src,'-i','emblem.png','-i','EMR_Voice/06_MARPAT.mp4','-filter_complex',';'.join(vf),'-map','[out]','-map','17:a','-c:a','copy','-r',30,'-t',60,'-preset','veryfast','-crf',18,'-movflags','+faststart','Series_01-05/05_MARPAT.mp4')
render(6)
""")
v=new/'05_MARPAT.mp4'
def digest(f):return sp.check_output(['../../ffmpeg.exe','-v','error','-i',str(f),'-map','0:a','-c','copy','-f','hash','-'])
assert digest(v)==digest(old/'06_MARPAT.mp4')
run('-ss',51,'-i',v,'-vf','crop=640:110:0:175','-frames:v',1,'check05.png')
with zipfile.ZipFile('Camouflage_01-05.zip','x') as z:
 for f in sorted(new.iterdir()):z.write(f,f.name)
with zipfile.ZipFile('Camouflage_01-05.zip') as z:print(z.namelist(),z.testzip())
