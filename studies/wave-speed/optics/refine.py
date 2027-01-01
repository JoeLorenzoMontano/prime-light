"""Higher-order cross-check of the closest contrasts and a shorter guide."""
from experiment import ROOT,GRIDS,CASES,evaluate,write,np,json,csv

def main():
    arc=json.loads((ROOT/'frozen.json').read_text())
    with (ROOT/'resonances.csv').open() as f:
        previous=list(csv.DictReader(f))
    GRIDS['higher']=(4,19,7)
    logs=[]; stats=[]
    for name in ['ideal','contrast_6.9','short_5']:
        rows,info,f=evaluate(name,CASES[name],'higher',arc)
        old=np.array([float(r['frequency_hz']) for r in previous if
                     r['case']==name and r['grid']=='fine' and r['target_hz']])
        info['max_change_14_hz']=np.max(abs(old-f))
        target=np.array(arc['targets'])
        x=f[:8]
        ratio=x@target[:8]/(x@x)
        info['recalibrated_scale_hz']=ratio*arc['scale']
        for label,sl in [('fit',slice(8)),('test',slice(8,14))]:
            info['recalibrated_'+label+'_rmse_hz']=np.mean((ratio*f[sl]-target[sl])**2)**.5
        logs.extend(rows)
        stats.append(info)
        write('refined_metrics.csv',stats)
    write('refined_resonances.csv',logs)
if __name__=='__main__':main()
