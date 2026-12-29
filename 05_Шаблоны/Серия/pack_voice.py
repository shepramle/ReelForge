from mix import *
import zipfile
base=P('EMR_Voice')
files=sorted(base.glob('*.mp4'))
assert len(files)==5
args=[];filters=[]
for j,f in enumerate(files):
 t=sp.run(['../../ffmpeg.exe','-hide_banner','-i',str(f)],capture_output=True).stderr.decode()
 assert 'Duration: 00:01:00.00' in t and 'Audio: aac' in t and '1080x1920' in t
 args+=['-i',f]
 filters.append(f'[{j}:a]atrim=end={ [5,5.9,5.9,5.9,5.9,5.9][j]},asetpts=PTS-STARTPTS,afade=t=out:st={4.85 if j==0 else 5.75}:d=0.15[a{j}]')
 print(f)
filters.append(''.join(f'[a{j}]' for j in range(5))+'concat=n=5:v=0:a=1[a]')
run(*args,'-filter_complex',';'.join(filters),'-map','[a]','-b:a','160k',base/'Voices.mp3')
with zipfile.ZipFile('Camouflage_EMR_Voice.zip','x') as z:
 for f in files+sorted(base.glob('*.txt')):z.write(f,f.name)
with zipfile.ZipFile('Camouflage_EMR_Voice.zip') as z:assert len(z.namelist())==10 and z.testzip()==None

