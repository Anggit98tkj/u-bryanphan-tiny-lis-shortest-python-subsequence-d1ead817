from bisect import*;import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());g=open('/output/'+f[:-2]+'out','w')
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  k=bisect_left(d,x:=next(a));d[k:k+1]=x,
 print(len(d),file=g)
# LIS
