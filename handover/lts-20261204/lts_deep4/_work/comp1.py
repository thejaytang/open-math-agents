from sympy import isprime, divisors, totient, divisor_sigma, factorint
import math
from math import gcd
# mo-306760
print('mo-306760')
for n in range(1,200000):
    s=sum(d for d in divisors(n) if gcd(d,n//d)!=1)
    if s==n: print(' hit',n, n%4==0 and (divisor_sigma(n//4)==2*(n//4)))
# mo-470571
print('mo-470571')
for n in range(2,200,2):
    a=n*n+1;b=n**4+1
    Ja=(pow(2,a-1,a*a)-1)%(a*a); Jb=(pow(2,b-1,b*b)-1)%(b*b)
    if not Ja<Jb: print(' counter',n,Ja,Jb)
# mse-3587363
print('mse-3587363')
for n in range(1,40):
    f=math.factorial(n)
    for k in range(4,n):
        m=f+k
        for b in range(2,int(math.log2(m))+2):
            a=round(m**(1/b))
            for aa in (a-1,a,a+1):
                if aa>0 and aa**b==m: print(' counter',n,k,aa,b)
# mo-499750
print('mo-499750')
from sympy import primerange
P=list(primerange(3,2000))
for k in range(79,300000):
    ok=False
    for p in P:
        if p> k%p + (k//p)%p and p>2*k**0.5+5: break
        if p<=k%p+(k//p)%p: ok=True;break
    if not ok: print(' counter',k)
