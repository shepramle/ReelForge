from detail import *
s=P('../orbit.ass').read_text(encoding='utf-8-sig').split('Dialogue:')[0]
def ts(t):return '0:00:%05.2f'%t if t<60 else '0:01:00.00'
def add(a,b,t,x):
 global s
 s+=f'Dialogue: 0,{ts(a)},{ts(b)},A,,0,0,0,,{{{t}}}{x}\n'
lime=r'\1c&H86EBDB&'
names=dict(enumerate(dict.fromkeys(re.findall('href="/wiki/File:([^"]+)',P('cat.html').read_text(encoding='utf8')))))
names[200]='Tropentarn.png'
cr={0:'Randis Monroe  /  DVIDS',1:'George Sisting  /  US Navy',22:'Shawn Pierce  /  US Army',28:'Gertrud Zach  /  US Army',35:'AndreasH  /  CC BY-SA 3.0',56:'Thimbleweed  /  CC BY-SA 3.0',64:'Santeri Viinamäki  /  CC BY 4.0',200:'Skjoldbro  /  CC BY-SA 4.0'}
credits='FLECKTARN • 2026 • ReelForge\nВидеомонтаж и адаптация — CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/\nФото кадрированы, масштабированы, добавлены движение и текст. Видеофрагменты сокращены, кадрированы, цвет скорректирован, звук заменён. Музыка и синтетическая речь — Sound. Авторы и ведомства не участвуют в создании ролика и не выражают одобрения.\n\n'
for i,c in cr.items():
 credits+=c+(' • Public domain' if i in [0,1,22,28] else '')+'\n'+('https://www.dvidshub.net/video/920226/saber-strike-24-german-soldiers-conduct-live-fire-training-exercise' if not i else 'https://commons.wikimedia.org/wiki/File:'+names[i])+'\n\n'
P('Sources.txt').write_text(credits+'https://creativecommons.org/licenses/by-sa/3.0/\nhttps://creativecommons.org/licenses/by/4.0/\nСправка https://www.bundeswehr.de/de/ueber-die-bundeswehr/selbstverstaendnis-bundeswehr/uniformen-bundeswehr\nhttps://en.wikipedia.org/wiki/Flecktarn',encoding='utf-8-sig')
for j,(a,i,*_) in enumerate(shots):
 b=shots[j+1][0] if j+1<len(shots) else 60
 add(a,b,r'\an7\pos(65,145)\fs30\bord2\b0',cr[i])
for a,b,k,x in [(0,5,1,'FLECKTARN'),(5,9.5,2,'ФЛЕКТАРН'),(9.5,15,3,'1991'),(15,20,4,'FLECK + TARN'),(20,28,5,'5 ЦВЕТОВ'),(28,33,6,'МАСШТАБ'),(33,39.5,7,'СВЕТ И ТЕНЬ'),(39.5,44.4,8,'СИЛУЭТ'),(44.4,49,9,'ЕВРОПА'),(49,54.5,10,'TROPENTARN'),(54.5,60,11,'FLECKTARN')]:
 add(a,b,r'\an7\move(58,320,58,280,0,240)\fs121\fnImpact\fad(100,130)\shad4'+lime,x)
 add(a,b,r'\an7\pos(65,235)\fs32\fsp4\bord2',f'ПОЛЕВАЯ ФОРМА    /    {k:02}')
rows=r'''0 Что общего у немецкого|камуфляжа
2.85 и солнечных бликов|в лесу?
5 Присмотритесь|к этим пятнам.
7.2 Перед вами|флектарн.
9.5 В 1991 году
11.3 Бундесвер принял|этот рисунок
13.1 для полевой формы.
15 В его названии|соединились
16.6 два немецких слова
18 пятно и маскировка.
20 У ткани пять цветов.
23.25 Зелёный в трёх тонах,
25.15 коричневый и чёрный.
28 Вблизи хорошо видны|отдельные точки.
31 А теперь отойдём|подальше.
33 Точки сливаются|в крупные пятна.
36 Так же выглядит свет,
37.4 пробивающийся|сквозь листву.
39.5 На таком фоне
40.6 глазу труднее уловить
42 очертания плеч и рук.
44.4 Лесная расцветка|рассчитана
46.3 на природу|Центральной Европы.
49 А для засушливых|районов
50.8 создали трёхцветный|вариант
52.8 с песочным фоном.
54.5 Снова взгляните|на форму.
56.6 Видите, как меняется|рисунок с расстоянием?'''
rows=[r.split(' ',1) for r in rows.splitlines()]
for j,(a,x) in enumerate(rows):
 add(float(a),float(rows[j+1][0]) if j+1<len(rows) else 59.8,r'\move(516,1410,516,1385,0,140)\fnArial\fs72\bord4\shad3\fad(60,50)',x.replace('|',r'\N{'+lime+'}'))
for j in range(300):add(j/5,(j+1)/5,r'\an7\pos(65,1530)\p1'+lime,f'm 0 0 l {3*j+3} 0 {3*j+3} 6 0 6')
P('film.ass').write_text(s,encoding='utf8')
run('-f','concat','-safe','0','-i','cuts2.txt','-i','music-60s-05b2279a3d5a.wav','-i','music-30s-739ab51c3166.wav','-i','music-60s-01618cd2efb5.wav','-filter_complex',"[1:a]volume=0:enable='between(t,19.96,27.96)'[v];[2:a]atrim=start=20:end=29,asetpts=PTS-STARTPTS,atempo=1.09,volume=0.77,afade=t=out:st=7.86:d=0.14,adelay=20000:all=1[p];[v][p]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-2:LRA=7[n];[3:a]loudnorm=I=-29:TP=-5:LRA=8,afade=t=out:st=58.8:d=1.2[m];[n][m]amix=inputs=2:normalize=0,alimiter=limit=0.94[a]",'-map','0:v','-map','[a]','-vf',"eq=contrast=1.05:saturation=0.95,drawbox=y=0:w=iw:h=490:color=black@0.30:t=fill,drawbox=y=1240:w=iw:h=680:color=black@0.45:t=fill,ass=film.ass",'-t','60','-c:v','libx264','-preset','veryfast','-crf','18','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','Flecktarn_Final.mp4')

