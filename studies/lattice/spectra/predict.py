"""Set arithmetic on measured frequencies. No reference heights and no test spectrum."""
from geometry import HOME,np,write
EPS=1e-5
def data(name,grid='A'):
    return np.loadtxt(HOME/(name+'_'+grid+'.csv'),skiprows=1)
def pair(x,y,tol=EPS):
    """One-to-one ordered matches."""
    i=j=0;left=[];right=[]
    while i<len(x) and j<len(y):
        d=x[i]-y[j]
        if abs(d)<tol:left.append(i);right.append(j);i+=1;j+=1
        elif d<0:i+=1
        else:j+=1
    return np.array(left,dtype=int),np.array(right,dtype=int)
def predict(grid):
    s=data('square',grid);t=data('triangle',grid);diff=data('difference',grid)
    i,j=pair(s,t)
    base=s[i]
    one,two=np.delete(s,i),np.delete(t,j)
    u,v=pair(one,diff)
    if len(u)!=len(one):raise ValueError('Square remainder absent from difference')
    three=np.delete(diff,v)
    out=dict(shared=base,square_only=one,triangle_only=two,remaining=three,predicted=np.sort(np.r_[two,three]))
    for k,h in out.items():
        print(k,len(h),h[:4],h[-1],min(np.diff(h)))
        np.savetxt(HOME/(k+'_'+grid+'.csv'),h,header='height',comments='',fmt='%.14f')
    return out
if __name__=='__main__':
    for g in 'AB':predict(g)
