"""Score saved sign changes. Count and order are checked independently of the reference solver."""
from crossings import *
from score import write
def pair(z,y,tol):
    # Maximum cardinality one-to-one matching on two sorted real sequences at a fixed tolerance.
    i=j=0; pairs=[]
    while i<len(z) and j<len(y):
        d=z[i]-y[j]
        if abs(d)<=tol:
            pairs.append((i,j));i+=1;j+=1
        elif d<0:i+=1
        else:j+=1
    return len(pairs)
def audit():
    data=array('band.csv');y=data['primary']
    out=[];more=[]
    for tag in ['circle_fine_wide','circle_fine_wide_dense','circle_wide','circle_fine_peaks','exact_rs','without11','noise_1e7','noise_1e5','noise_1e4','noise_1e3','noise_1e2','even','odd']:
        if not (BASE/(tag+'_roots.csv')).exists():continue
        tab=array(tag+'_roots.csv');z=tab['height']
        i=np.searchsorted(y,z).clip(1,len(y)-1)
        d=np.minimum(abs(z-y[i]),abs(z-y[i-1]))
        row=dict(method=tag,sign_changes=len(z),possible_jumps=np.sum(abs(tab['residual'])>1e-5),reference=len(y),
            matched001=pair(z,y,.001),matched01=pair(z,y,.01),matched05=pair(z,y,.05),median_nearest=np.median(d),p95_nearest=np.quantile(d,.95))
        print(row,flush=True);out.append(row)
        if len(z)==len(y):
            e=abs(z-y)
            more.append(dict(method=tag,mae=e.mean(),median=np.median(e),p95=np.quantile(e,.95),maximum=e.max(),
                worst_rank=data['rank'][e.argmax()],gap_corr=np.corrcoef(np.diff(z),np.diff(y))[0,1]))
            print(more[-1])
            if tag=='circle_fine_wide':
                np.savetxt(BASE/'band_errors.csv',np.column_stack((data['rank'],y,z,e)),delimiter=',',header='rank,reference,reconstruction,absolute_error',comments='',fmt=['%d']+['%.14f']*3)
    write('band_scores.csv',out)
    if more:write('ordered_errors.csv',more)
if __name__=='__main__':audit()
