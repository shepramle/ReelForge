import re,glob,html,urllib.parse as u
def names(i):
 t=open(str(i)+'.html',encoding='utf8').read()
 return list(dict.fromkeys(u.unquote(html.unescape(n)) for n in re.findall(r'File:([^"<>?#]+?\.(?:jpg|jpeg|png|webm))"',t,re.I)))
if __name__=='__main__':
 for f in glob.glob('?.html'):print(f,[(j,n[:28]) for j,n in enumerate(names(f[0])[:15])])
