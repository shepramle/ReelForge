from mix import *
from PIL import Image
out=Image.new('RGB',(840,6*214))
for i in range(1,7):
 files=glob.glob(f'0{i}*.mp4')
 if not files:continue
 f=files[0]
 t=sp.run(['../../ffmpeg.exe','-hide_banner','-i',f],capture_output=True).stderr.decode()
 print(f,re.findall(r'Duration: (.*?),',t))
 for j,a in enumerate([1,7,17,23,32,39,45,51,58]):
  img=sp.run(['../../ffmpeg.exe','-v','error','-ss',str(a),'-i',f,'-frames:v','1','-vf','scale=92:164','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
  if img:out.paste(Image.frombytes('RGB',(92,164),img),(j*93,(i-1)*166))
out.crop((0,0,840,996)).save('proof.jpg')
