import glob
from bisect import bisect_left as bl
f=glob.glob('/input/*.in')[0]
d=list(map(int,open(f).read().split()))
o=[];i=1
for _ in range(d[0]):
 n=d[i];i+=1;p=[];a=p.append
 for x in d[i:i+n]:
  j=bl(p,x)
  if j==len(p):a(x)
  else:p[j]=x
 i+=n;o.append(len(p))
open('/output/'+f.rsplit('/',1)[-1][:-3]+'.out','w').write('\n'.join(map(str,o)))
