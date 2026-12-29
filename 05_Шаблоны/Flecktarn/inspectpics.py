import re,glob,html
from PIL import Image,ImageDraw
out=Image.new('RGB',(750,600))
for j,f in enumerate(glob.glob('[0-9]*.jpg')):
 t=open(f[:-3]+'html',encoding='utf8').read()
 print(f,re.findall('class="licensetpl_short".*?>(.*?)<',t)[:4],re.sub('<.*?>','',t.split('id="fileinfotpl_aut')[-1][:550]).strip()[:70])
 a=Image.open(f);a.thumbnail((147,130));x=j%5*150;y=j//5*150;out.paste(a,(x,y));ImageDraw.Draw(out).text((x,y+130),f)
out.save('sheet.jpg')
