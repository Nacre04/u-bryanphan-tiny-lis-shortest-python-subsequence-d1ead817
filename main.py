import os;from bisect import*
p='/input/';i=os.listdir(p)[0];d=[*map(int,open(p+i).read().split())][1:]
w=open('/output/%sout'%i[:-2],'w')
while d:
 m,*d=d;a=[]
 for x in d[:m]:j=bisect_left(a,x);a[j:j+1]=x,
 d=d[m:];print(len(a),file=w)