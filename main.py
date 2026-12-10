from glob import*
from bisect import*
f=glob('/input/*.in')[0]
d=map(int,open(f).read().split())
z=''
for _ in[0]*next(d):
 q=[]
 for x in[next(d)for _ in[0]*next(d)]:j=bisect_left(q,x);q[j:j+1]=x,
 z+=f'{len(q)}\n'
open('/output/'+f[7:-3]+'.out','w').write(z)