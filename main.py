from bisect import*;import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());o=[]
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  k=bisect_left(d,x:=next(a));d[k:k+1]=x,
 o+=[len(d)]
print(*o,sep='\n',file=open('/output/'+f[:-2]+'out','w'))
