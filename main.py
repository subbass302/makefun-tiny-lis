from glob import*
from bisect import*
f=glob('/input/*.in')[0]
d=map(int,open(f).read().split())
o=''
for _ in[0]*next(d):
 p=[]
 for x in[next(d)for _ in[0]*next(d)]:j=bisect_left(p,x);p[j:j+1]=x,
 o+=f'{len(p)}\n'
open('/output/'+f[7:-3]+'.out','w').write(o)