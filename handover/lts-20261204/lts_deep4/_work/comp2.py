from sympy import primerange, n_order, totient
import math
# mo-479419: stable value of 2^^n mod m
from functools import lru_cache
def tower_mod(m, h):
    # 2^^h mod m, exact for small h
    if m==1: return 0
    if h==0: return 1%m
    # compute via generalized Euler: 2^x mod m with x = 2^^(h-1)
    t=int(totient(m))
    e=tower_mod(t,h-1)
    # if real tower value small use exact
    vals=[1,2,4,16,65536]
    if h-1 < len(vals): return pow(2,vals[h-1],m)
    return pow(2,e+ t*20,m)  # x >= log2 m guaranteed for large h
hits=[]
for p in primerange(3,200000):
    v=tower_mod(p,60)
    if (v+3)%p==0: hits.append(p)
    if len(hits)>=5: break
print('mo-479419 hits',hits)
