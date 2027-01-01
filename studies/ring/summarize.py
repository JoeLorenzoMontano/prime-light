"""Summaries for the viewer and report."""
from ring import *
def summary():
    records=[]
    for m in [24,60]:
        with (ROOT/f'noise{m}.csv').open() as f:r=list(csv.DictReader(f))
        for kind,level in dict.fromkeys((x['model'],x['level']) for x in r):
            sub=[x for x in r if x['model']==kind and x['level']==level]
            row=dict(sites=m,model=kind,level=level,trials=len(sub))
            for name in ['matched','unmatched_reference','unmatched_observed','first','errors_5000','errors_10000']:
                z=np.array([int(x[name]) for x in sub])
                row[name]=float(np.median(z))
                if name in ('first','errors_10000'):row[name+'_min']=min(z);row[name+'_max']=max(z)
            records.append(row)
    return records
if __name__=='__main__':write('noise_summary.csv',summary())
