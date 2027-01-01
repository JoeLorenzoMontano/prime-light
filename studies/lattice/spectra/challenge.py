"""Independent length scans of the test pair. No predicted or reference heights used."""
from geometry import FORMS, GRIDS, kernel, trace, extract, write, np, HOME

PAIR={'first15':(1,1,4),'second15':(2,1,2)}
def challenge(grid):
    FORMS.update(PAIR)
    a,b=[kernel(k,grid) for k in PAIR]
    rows=[]
    for k,x in [('challenge',a-b),('wrong_weight',a-1.01*b),('plus15',a+b)]:
        y=trace(x,grid)
        roots,n=extract(y,GRIDS[grid][0])
        print(grid,k,n,len(roots),roots[:4],roots[-2:])
        rows.append(dict(grid=grid,form=k,grid_sign_changes=n,refined=len(roots),closest_gap=min(np.diff(roots))))
        np.savetxt(HOME/(k+'_'+grid+'.csv'),roots,header='height',comments='',fmt='%.14f')
    write('results_'+grid,rows)
if __name__=='__main__':
    for grid in GRIDS: challenge(grid)
