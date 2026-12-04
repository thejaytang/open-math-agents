def v2(n):
    c=0
    while n%2==0 and n>0: n//=2; c+=1
    return c
bad=[(p,e) for p in range(0,201) for e in range(1,13) if v2(p**e+1) > (v2(p+1) if e%2 else 1)]
print('counterexamples:',bad[:10],len(bad))
