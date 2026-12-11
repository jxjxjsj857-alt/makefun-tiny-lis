from bisect import*
import os
i=os.listdir('/input')[0];a=map(int,open('/input/'+i).read().split());r=[]
for _ in range(next(a)):
 p=[]
 for _ in range(next(a)):
  x=next(a);j=bisect_left(p,x);p[j:j+1]=[x]
 r+=[str(len(p))]
open('/output/'+i[:-2]+'out','w').write('\n'.join(r))
