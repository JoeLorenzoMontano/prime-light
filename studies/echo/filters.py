"""Three and five scale comparisons from the source return alone."""
from scan import *
def bank(tag='A'):
    h,alpha,lo,hi,speed={'A':(.00032,ALPHA,-5.15,5.95,1.),'B':(.000285,PI/4-.0026,-5.35,6.05,1.23)}[tag]
    u=np.arange(int(lo/h),1+int(hi/h))*h
    field={}
    for k in (1,2,3,.5,1/3):
        field[k]=measure(u-np.log(k),0.,alpha,speed)
    return u,field

def mix(field):
    a=3*field[1]-field[2]-2*field[.5]
    b=4*field[1]-field[3]-3*field[1/3]
    return {'three':a,'five':a+b,'asymmetric':2*field[2]-field[1]-field[3],'opposed':a-.11*b}

def clean(grid):
    u,Y=bank(grid)
    rows=[]
    for name,f in mix(Y).items():
        s,c,r=mirror(u,f)
        v,bad,dt=locate(u,f,step=.04 if grid=='A' else .028)
        count=lambda x:sum(x)
        inner=v[(v.real>1e-7)&(v.real<1-1e-7)]
        edge=(abs(v.real)<1e-7)|(abs(1-v.real)<1e-7)
        non=v[~edge&(abs(v.real-.5)>.05)]
        rows.append(dict(case=name,grid=grid,weight=s,center=c,overlap=r,total=len(v),interior=len(inner),edges=count(edge),others_inside=count(abs(inner.real-.5)>1e-5),negative_windings=bad))
        print(rows[-1],np.min(np.minimum(abs(non.real),abs(1-non.real)),initial=2),flush=True)
        np.savetxt(ROOT/(name+'_'+grid+'.csv'),np.c_[v.real,v.imag],delimiter=',',header='real,height',comments='',fmt='%.13f')
    save('bank_'+grid,rows)
if __name__=='__main__':
    for g in 'AB':clean(g)
