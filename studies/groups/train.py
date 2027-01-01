from spectral import *
from forecast import truth
def train():
    T=520
    cap=23500
    ok=truth(30000)
    x=np.arange(10000,cap+1)
    x=x[np.gcd(x,60)==1]
    target=ok.astype(float)
    for p in np.where(ok)[0]:
        j=2
        while p**j<len(ok):
            target[p**j]=1/j
            j+=1
    styles=[(s,h) for s in ('point','four','six','forty','twentytwo','lobes','small') for h in (.12,.35,.65)]
    scores,count=signal(x,T,styles)
    print('T,count',T,count)
    for (s,h),v in zip(styles,scores.T):
        c=WEIGHTS[s]
        goal=sum(c[abs(i)]*target[x+60*i] for i in range(-len(c)+1,len(c)))
        err=abs(v-goal)
        print(s,h,'first err',min(x[err>=.5],default=cap), '98th pct by band', [round(float(np.quantile(err[(x>z)&(x<=z+2500)],.98)),3) for z in range(10000,22001,2500)])
if __name__=='__main__':train()
