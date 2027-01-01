"""Test an extension to 60 sites using the multiplicative coordinates mod 3,4 and 5."""
from ring import *
def complex_channels():
    out={}
    for i in range(2):
        for j in range(2):
            for h in range(4):
                values={}
                for n in range(1,60):
                    if math.gcd(n,60)!=1:continue
                    a=1 if n%4==1 else -1
                    b=1 if n%3==1 else -1
                    c=1j**([1,2,4,3].index(n%5))
                    values[n]=a**i*b**j*c**h
                out[8*i+4*j+h]=primitive(values,60)
    return out

def generate_phase(tag):
    ch=complex_channels()
    obs=signals(ch,tag,60)
    rows=[]
    for k,(y,_) in obs.items():
        t=roots(response(y,len(ch[k]),tag),tag)
        print(tag,k,len(ch[k]),len(t),t[:2],t[-1],min(np.diff(t)),flush=True)
        rows.extend(dict(channel=k,height='%.13f'%x) for x in t)
    write('phase_'+tag+'.csv',rows)
if __name__=='__main__':
    for tag in sys.argv[1:] or GRIDS:generate_phase(tag)
