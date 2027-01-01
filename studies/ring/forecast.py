"""Retrospective 24 and advance 60 collision model, using known primes for diagnostics."""
from ring import np,write
def truth(N):
    ok=np.ones(N+1,bool);ok[:2]=False
    for n in range(2,int(N**.5)+1):
        if ok[n]:ok[n*n::n]=False
    return ok
def neighbors(m,T=1420,cap=30000):
    ok=truth(cap+10*m)
    p=np.arange(7,cap+1);p=p[ok[p]]
    est=np.ones(len(p))
    rows=[]
    for j in range(1,11):
        for direction in [1,-1]:
            q=p+j*m*direction
            use=(q>=7)&ok[np.maximum(0,q)]
            y=q[use];x=p[use];u=T*np.log(y/x)/np.pi
            K=np.sinc(u)-.5*(np.sinc(u-2)+np.sinc(u+2))
            est[use]+=np.sqrt(x/y)*np.log(y)/np.log(x)*K
        k=np.where(est<=.75)[0][0]
        rows.append(dict(modulus=m,height=T,steps=j,first=p[k],estimate=est[k]))
    return rows
if __name__=='__main__':
    r=neighbors(24)+neighbors(60)
    write('forecast.csv',r)
    print(r[9],r[-1])
