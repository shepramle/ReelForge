import sys,wave,subprocess
sys.path.insert(0,'lib')
import torch
torch.set_num_threads(3)
model=torch.package.PackageImporter('v5_2_ru.pt').load_pickle('tts_models','model')
rate=48000
allclips=[]
for j,name in enumerate(['aidar','eugene','baya','kseniya'],1):
 parts=[]
 for text in ['Перед вами немецкий камуфл+яж фл+ектарн.', 'В классическом рисунке пять цвет+ов: три отт+енка зелёного, краснов+ато-кор+ичневый и чёрный.','Издалека мелкие точки сливаются в крупные пятна.']:
  t=model.apply_tts(text=text,speaker=name,sample_rate=rate).detach().cpu().flatten()
  ix=torch.where(t.abs()>.005)[0]
  t=t[max(0,int(ix[0])-2400):int(ix[-1])+6500]
  parts.extend([t,torch.zeros(9600)])
 data=torch.cat(parts)
 file=f'{j:02}_{name}'
 with wave.open(file+'.wav','wb') as f:
  f.setparams((1,2,rate,0,'NONE',''));f.writeframes((data/data.abs().max()*28500).short().numpy().tobytes())
 subprocess.run(['../../ffmpeg.exe','-n','-loglevel','error','-i',file+'.wav','-af','loudnorm=I=-17:TP=-2:LRA=8','-ar','48000','-b:a','160k',file+'.mp3'],check=True)
 print(file,len(data)/rate,flush=True)
 allclips.append("file '"+file+".mp3'")
open('order.txt','w').write('\n'.join(allclips))
subprocess.run(['../../ffmpeg.exe','-n','-loglevel','error','-f','concat','-i','order.txt','-c','copy','Compare.mp3'],check=True)
