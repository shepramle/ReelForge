exec(open('get.py').read().split("get('https://en.")[0])
exec('def work(pair):'+open('get.py').read().split('def work(pair):')[1].split('with cf.')[0])
for i,n in [(7,'ERDL_pattern'),(8,'Denison_smock'),(9,'Flora_camouflage')]:
 if not get('https://en.wikipedia.org/wiki/'+n,str(i)+'.html'):
  for j in [0,1]:work((i,j))
