from itertools import combinations
def free(S,k):
    s=set(S)
    for a in S:
        for d in range(1,max(S)+1):
            if all(a+i*d in s for i in range(k)): return False
    return True
for N in range(1,13):
    res=[]
    for k in (3,4):
        best=0;wit=None
        for m in range(N,0,-1):
            for S in combinations(range(1,N+1),m):
                if free(S,k): best=m;wit=S;break
            if best: break
        res.append((k,best,wit))
    print(N,res)
