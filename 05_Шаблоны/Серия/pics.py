from names import *
from PIL import Image,ImageDraw,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
out=Image.new('RGB',(720,700))
for j,f in enumerate(sorted(glob.glob('???.jpg'))):
 t=html.unescape(open(f[:-3]+'html',encoding='utf8').read())
 print(f[:3],re.findall('licensetpl_short[^>]*>(.*?)<',t)[:2],re.sub(r'<[^>]*>','',t.split('fileinfotpl_aut')[-1][:500]).split('lang="en">')[-1].strip().replace('\n',' ')[:48])
 a=Image.open(f);a.thumbnail((118,98));x=j%6*120;y=j//6*115;out.paste(a,(x,y));ImageDraw.Draw(out).text((x,y+98),f[:3])
out.save('sheet.jpg')
