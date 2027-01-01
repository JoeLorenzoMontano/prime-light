"""Additional lattice transforms for a complete set of signs for residues modulo 24."""
from predict import HOME, data, pair, write, np
from geometry import FORMS, GRIDS, kernel, trace, extract
EXTRA={7:[(1,1,2)],8:[(1,0,2)],24:[(1,0,6),(2,0,3)],
       84:[(1,0,21),(2,2,11),(3,0,7),(5,4,5)],
       168:[(1,0,42),(2,0,21),(3,0,14),(6,0,7)]}

def scan(grid):
    rows=[]
    for D,forms in EXTRA.items():
        vals=[]
        for i,q in enumerate(forms):
            key=f'{D}_{i}'
            FORMS[key]=q
            vals.append(kernel(key,grid))
        work={7:[('m7','shared')],8:[('m8','shared')],24:[('m24','shared'),('p8','triangle_only')],
              84:[('p12','m7')],168:[('p24','m7')]}[D]
        for key,common in work:
            a=sum(vals) if key.startswith('m') else sum(vals[:len(vals)//2])-sum(vals[len(vals)//2:])
            roots,n=extract(trace(a,grid),GRIDS[grid][0])
            c=data(common,grid)
            i,j=pair(roots,c)
            print(grid,key,n,len(roots),len(j),len(c),max(abs(c[j]-roots[i])),flush=True)
            if len(c)!=len(j):raise ValueError('Unmatched shared heights')
            r=np.delete(roots,i)
            rows.append(dict(grid=grid,channel=key,raw=n,refined=len(roots),removed=len(j),remainder=len(r),max_residual=max(abs(c[j]-roots[i]))))
            np.savetxt(HOME/(key+'_'+grid+'.csv'),r,header='height',comments='',fmt='%.14f')
    write('extended_'+grid,rows)
if __name__=='__main__':
    for grid in GRIDS:scan(grid)
