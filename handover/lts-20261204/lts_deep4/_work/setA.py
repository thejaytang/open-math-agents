import math
from collections import Counter
mx=0;cnt=Counter()
for n in range(2,60001):
    m=n*n-1
    # a divides n^2-1, a<n, n | a^2-1
    c=0; L=[]
    d=1
    while d*d<=m:
        if m%d==0:
            for a in {d,m//d}:
                if 1<=a<n and (a*a-1)%n==0: c+=1; L.append(a)
        d+=1
    cnt[c]+=1
    if c>3: print('COUNTER',n,sorted(L))
print(cnt)
