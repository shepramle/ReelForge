from mix import *
import zipfile
with zipfile.ZipFile('Camouflage_Files.zip','x') as z:
 for i in range(1,7):
  f=max(glob.glob(f'0{i}*.mp4'),key=len)
  t=sp.run(['../../ffmpeg.exe','-hide_banner','-i',f],capture_output=True).stderr.decode()
  print(f,re.findall('Duration: (.*?),',t),'1080x1920' in t,'Audio: aac' in t)
  z.write(f);z.write(f'0{i}_Credits.txt')
  if i>=4:run('-ss',51,'-i',f,'-frames:v',1,'-vf','scale=180:320',f'check{i}.jpg')
with zipfile.ZipFile('Camouflage_Files.zip') as z:print(len(z.namelist()),z.testzip())
