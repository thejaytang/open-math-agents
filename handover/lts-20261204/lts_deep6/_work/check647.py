from itertools import product
def d(n): return 0 if n==0 else sum(1 for i in range(1,n+1) if n%i==0)
P=[2,3,5,7,11,13]; bad=0
for u in range(0,61):
  for k in range(0,4):
    for L in product(P,repeat=k):
      pr=1
      for x in L: pr*=x
      if d(u*pr) > 2**k*d(u): bad+=1
print('bad',bad)
