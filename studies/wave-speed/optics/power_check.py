"""Pointwise-impedance control using the independently locked power-law fit."""
from experiment import ROOT,GRIDS,evaluate,write,np,json

def main():
    arc=json.loads((ROOT/'power_input.json').read_text())
    power,a,b=arc['law']
    assert a==b==0
    arc['heights'].reverse()  # x reflection puts minimum on the right
    arc['targets']=json.loads((ROOT/'frozen.json').read_text())['targets']
    GRIDS['higher']=(4,19,7)
    logs=[]; stats=[]; old=None
    for grid in ('fine','higher'):
        rows,info,f=evaluate('power_'+str(arc['seed']),dict(power=power,H=6.),grid,arc)
        assert len(f)==14
        info.update(power=power,scale_hz=arc['scale'],
                    max_change_14_hz=None if old is None else np.max(abs(old-f)))
        old=f
        stats.append(info)
        logs.extend(rows)
    write('power_metrics.csv',stats)
    write('power_resonances.csv',logs)
if __name__=='__main__':main()
