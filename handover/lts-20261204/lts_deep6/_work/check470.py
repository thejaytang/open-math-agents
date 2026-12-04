import random
for _ in range(100000):
    s,D,p,q,E=[random.randint(-50,50) for _ in range(5)]
    x=D*p-s; y=D*q-s
    L=x*y+D*E-s*(s+D); R=s*((p+1)*(q+1))-((s+D)*(p*q)+E)
    assert L==-D*R
print('ok')
