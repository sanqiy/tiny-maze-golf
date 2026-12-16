import glob
def f(s):
 t=iter(s.split());o=[];n=lambda:int(next(t))
 for _ in[0]*n():
  r,c=n(),n()+1;j='#'.join(next(t)for _ in[0]*r);d={j.find('S'):0};q=[*d]
  for x in q:
   for y in x-1,x+1,x-c,x+c:
    if 0<=y<len(j)and j[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
  o+=str(d.get(j.find('E'),-1)),
 return'\n'.join(o)
p=glob.glob('/input/*.in')
for a in p:open('/output/'+a[7:-2]+'out','w').write(f(open(a).read())+'\n')
p or print(f(open(0).read()))
