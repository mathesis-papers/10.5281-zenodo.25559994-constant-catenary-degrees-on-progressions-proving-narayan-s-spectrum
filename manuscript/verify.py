from itertools import combinations
from math import gcd

def fiber(g,n):
    if len(g)==1:
        if n%g[0]==0:
            yield (n//g[0],)
        return
    for j in range(n//g[-1]+1):
        for v in fiber(g[:-1],n-j*g[-1]):
            yield v+(j,)

def test(g,n,r,m):
    F=list(fiber(g,n))
    J=[(sum(i*v for i,v in enumerate(z))-r)//a for z in F]
    assert set(J)==set(range(max(J)+1))
    assert (max(J)>0)==(m>=0)
    if m==0: assert max(J)==1
    B=h+1 if m<0 else D
    edges=[]
    costs={}
    for i,l in combinations(range(len(F)),2):
        z,y=F[i],F[l]
        dist=max(sum(z),sum(y))-sum(map(min,z,y))
        if dist<=B: edges.append((dist,i,l))
        if min(J[i],J[l])==0 and J[i]!=J[l]:
            j=max(J[i],J[l])
            costs[j]=min(dist,costs.get(j,dist))
    last=0
    for j in range(1,max(J)+1):
        W=r+j*a
        qj=(W+k-1)//k
        eps=int(r>0 and W-k*(qj-1)==1)
        assert costs[j]==r+h*(qj-r)+j*d-eps>last
        last=costs[j]
        counts[5]+=1
    groups=list(range(len(F)))
    for b in ([B] if m<0 else [B-1,B]):
        for dist,i,l in edges:
            x,y=groups[i],groups[l]
            if dist<=b and x!=y:groups=[x if v==y else v for v in groups]
        if b<B:
            low={u for u,j in zip(groups,J) if j==0}
            assert len(low)==1 and all(u not in low for u,j in zip(groups,J) if j)
            if m==0:assert len(set(groups))==2
        else:assert len(set(groups))==1
    return len(set(J))

counts=[0]*7
for a in range(3,12):
    for k in range(2,a):
        for d in range(1,5):
            if gcd(a,d)!=1:continue
            for h in range(2,6):
                g=[a]+[a*h+i*d for i in range(1,k+1)]
                counts[0]+=1
                for r in range((a-2)//(k-1)+1):
                    q=(a+r+k-1)//k
                    e=int(r>0 and a+r==1+k*(q-1))
                    D=r+h*(q-r)+d-e
                    start=a*h*q+(a+r)*d
                    assert D>h+1
                    for n in range(d*r%a,start,a):
                        if next(fiber(g,n),None) is None:continue
                        test(g,n,r,(n-start)//a)
                        counts[6]+=1
                    for m in (range(11) if a<=8 else [0]):
                        levels=test(g,start+m*a,r,m)
                        counts[1]+=1
                        counts[2]+=e
                        counts[3]+=levels>=3
                        counts[4]=max(counts[4],levels)
print(counts)
