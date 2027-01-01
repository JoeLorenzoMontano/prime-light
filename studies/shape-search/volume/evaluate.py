"""Evaluate candidate shapes and scales from frozen.json without refitting."""
from solver import np,tones,box
from pathlib import Path
import json,csv,sys

def measure(err,spacing):
    return dict(mae_hz=float(np.mean(abs(err))),rmse_hz=float(np.mean(err**2)**.5),
                max_hz=float(np.max(abs(err))),rmse_spacings=float(np.mean(err**2)**.5/spacing))
def main(reference):
    frozen=json.loads(Path('frozen.json').read_text())
    with open(reference,encoding='utf-8') as f:
        rd=csv.DictReader(f)
        obs=np.array([500*float(next(rd)['reference']) for _ in range(14)])
    np.testing.assert_allclose(obs[:8],frozen['training_hz'])
    spacing=float(np.mean(np.diff(obs[8:])))
    print('mean held-out spacing',spacing)
    entries=[];raw=[]
    def calc(name,pred):
        errors=pred-obs
        info={'name':name,'fit':measure(errors[:8],spacing),'test':measure(errors[8:],spacing)}
        print(name, 'fit, test RMSE', round(info['fit']['rmse_hz'],2),
              round(info['test']['rmse_hz'],2),'Hz')
        entries.append(info)
        raw.extend([name,i+1,'fit' if i<8 else 'test',obs[i],pred[i],errors[i]] for i in range(14))
    for run in frozen['starts']:
        p=run['params'];s=run['scale']
        low=tones(p,20,14)*s
        high=tones(p,24,14)*s
        calc(str(run['seed']),high)
        entries[-1]['max_20_to_24_hz']=float(max(abs(low-high)))
        if run['seed']==frozen['winner_seed']:
            finest=tones(p,28,14)*s
            entries[-1]['max_24_to_28_hz']=float(max(abs(high-finest)))
    b=frozen['box']
    calc('rectangular',box(*b['params'],14)*b['scale'])
    calc('affine',np.polyval(frozen['affine_slope_intercept'],np.arange(1,15)))
    screen=np.loadtxt('screen.csv',skiprows=1,delimiter=',')
    print('screening points',len(screen),'apart from repeats',len(np.unique(screen[:,1:9],axis=0)))
    output=dict(winner_seed=frozen['winner_seed'],mean_internal_test_spacing_hz=spacing,models=entries,
                total_ritz_evaluations_during_training=sum(sum(t['evaluations'] for t in r['history'])+1
                         for r in frozen['starts']),median_screen_training_hz=np.median(screen[:,-1]),
                median_test_rmse_hz=np.median([e['test']['rmse_hz'] for e in entries[:8]]))
    Path('results.json').write_text(json.dumps(output,indent=2)+'\n')
    with open('predictions.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['model','index','set','target_hz','predicted_hz','error_hz']);w.writerows(raw)
if __name__=='__main__':main(sys.argv[1])
