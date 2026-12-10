import os
from bisect import*
i=os.listdir('/input')[0];d=[*map(int,open('/input/'+i).read().split())];w=open('/output/%sout'%i[:-2],'w');k=1
while d[k:]:
 a=[];m=d[k];k+=1
 for x in d[k:k+m]:j=bisect_left(a,x);a[j:j+1]=x,
 k+=m;print(len(a),file=w)