import math, sys
N=int(sys.argv[1])
divs=[[] for _ in range(N+1)]
for d in range(1,int(N**0.5)+1):
    for m in range(d*d,N+1,d):
        divs[m].append(d)
T={}
for a in range(1,N+1):
    s=set()
    for d in divs[a]:
        e=a//d
        if (e-d)%2==0 and e>d: s.add((e-d)//2)
    if len(s)>=6: T[a]=s
items=sorted(T.items(),key=lambda x:-len(x[1]))[:5000]
print('rich',len(T),len(items),flush=True)
found=0
for i,(a1,s1) in enumerate(items):
    for j in range(i+1,len(items)):
        a2,s2=items[j]; I=s1&s2
        if len(I)<5: continue
        for k in range(j+1,len(items)):
            a3,s3=items[k]; I3=I&s3
            if len(I3)<5: continue
            for l in range(k+1,len(items)):
                a4,s4=items[l]; I4=I3&s4
                if len(I4)>=5:
                    ts=sorted(I4)[:5]
                    A=sorted([0,a1,a2,a3,a4]); B=[t*t for t in ts]
                    assert all(math.isqrt(x+y)**2==x+y for x in A for y in B)
                    print('FOUND A=',A,'B=',B,flush=True); found+=1
                    if found>=3: sys.exit()
print('none')
