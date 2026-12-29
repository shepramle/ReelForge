from pathlib import Path
src=Path('final.py').read_text(encoding='utf-8-sig')
s=src[:src.index("rows=")].replace('Sources.txt','Credits_EN.txt').replace('ФЛЕКТАРН','THE PATTERN').replace('5 ЦВЕТОВ','5 COLORS').replace('МАСШТАБ','SCALE').replace('СВЕТ И ТЕНЬ','DAPPLED LIGHT').replace('СИЛУЭТ','SILHOUETTE').replace('ЕВРОПА','EUROPE').replace('ПОЛЕВАЯ ФОРМА','FIELD UNIFORM')
rows="""0 What does German|camouflage
2.4 have in common with sunlight|filtering through trees?
5 Look closely at these spots.
7.2 This is Flecktarn.
9.5 In 1991, the German military
12 adopted this pattern|for its field uniforms.
15 The name combines|two German words
17.6 meaning spot|and camouflage.
20 The classic pattern|uses just five colors.
23.4 Three shades of green,
25.5 reddish brown, and black.
28 Up close, you can see|individual dots.
31 Now take a step back.
33 The dots blend|into larger patches.
36 They resemble the dappled|light you see on a forest floor.
39.5 That makes it harder|to pick out the outline
42 of shoulders and arms.
44.4 The woodland colors suit|the forests of Central Europe.
49 For dry regions, designers|created a three-color version
52.5 with a sandy background.
54.5 Look at the uniform again.
56.6 See how the pattern|changes with distance?"""
exec(s+"rows="+repr(rows)+"\n"+src[src.index('rows=['):src.index("P('film.ass')")].replace('fs72','fs61'))
P('english.ass').write_text(s,encoding='utf8')
vf=src.split("'-vf',\"")[1].split('"')[0].replace('film.ass','english.ass')
run('-f','concat','-safe','0','-i','cuts2.txt','-vf',vf,'-r','30','-t','60','-an','-preset','veryfast','-crf','18','english_video.mp4')
