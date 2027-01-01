"""Post hoc pole proximity diagnostic. No reference sequence needed."""
from infer import HERE,recover,np

def compute():
    a=recover(np.loadtxt(HERE/'angles.txt'),.25,7,20,record_poles=True)
    first=np.loadtxt(HERE/'fine.csv',delimiter=',',skiprows=1)
    assert np.allclose(a[:,:2],first[:,:2],atol=1e-8,rtol=0)
    ok=first[:,2].astype(bool)
    print('Nearest-pole distances. Largest rejected',max(a[~ok,4]),'smallest kept',min(a[ok,4]))
    np.savetxt(HERE/'pole_check.csv',np.column_stack([a[:,4],ok]),
        delimiter=',',comments='',header='nearest_pole_distance,agreed',fmt=['%.10g','%d'])
    for tol in [1e-6,1e-5,1e-4,.001,.01,.05]:
        print('Agreement tolerance',tol,'nearest candidate count',sum(first[:,3]<=tol),
              '(nearest distance alone)')
if __name__=='__main__':
    compute()
