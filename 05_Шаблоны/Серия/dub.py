from mix import *
import shutil,sys,json,hashlib
base=P('EMR_Voice')
data=json.loads(P('data.json').read_text(encoding='utf-8-sig'))
for item in sys.argv[1:]:
 i,v=item.split(':');i=int(i)
 original=max(glob.glob(f'0{i}*.mp4'),key=len)
 dest=base/original.replace('_Final','')
 shutil.copyfile(f'0{i}_Credits.txt',base/f'0{i}_Credits.txt')
 if i==3:shutil.copyfile(original,dest)
 else:mix(original,v,'music-60s-01618cd2efb5.wav' if i==1 else data[i-2][2],dest)
 def check(f):
  return sp.check_output(['../../ffmpeg.exe','-v','error','-i',str(f),'-map','0:v','-c','copy','-f','hash','-'])
 assert check(original)==check(dest)
 print(dest,flush=True)
