"""Conservative local test with no use of reference coordinates in the rule."""
from score import (np, Path, positions, interior, select, TOL, nearest,
                   between, save, ROOT, summary, argparse)


def clear(z,j,d=TOL):
    """No ideal multiplier zero within d of an interior estimate if true."""
    assert np.all(interior(z))
    def f(k):
        return (1-k**z)*(1-k**(1-z))
    limit=3*np.log(2)*2**d+j*4*np.log(3)*3**d
    return abs(f(2)+j*f(3))>limit*d


def variants(a,b):
    x,_,paired = select(a,b)
    inner=b[interior(b)]
    y=inner[nearest(x,inner)[1]]
    veto=clear(x,1)
    return dict(single=x, paired=x[paired], guarded_single=x[veto],
                guarded_pair=x[veto&paired&clear(y,2)])


def audit(out):
    ref=.5+1j*np.loadtxt(ROOT/'reference.csv',delimiter=',',skiprows=1)
    report=[]
    for kind in ('newshared','newtaps'):
        for i in range(4):
            name=kind+str(i)+'_original'
            a,b=[positions(out/(name+'_'+str(j)+'.csv')) for j in (1,2)]
            for rule,values in variants(a,b).items():
                for lo,hi in [(10,6500),(1420,6500)]:
                    scores=summary(values[between(values,lo,hi)],ref[between(ref,lo,hi)])
                    report.append(dict(case=name,low=lo,high=hi,rule=rule,**scores))
    for rule in ('single','paired','guarded_single','guarded_pair'):
        for tag in ('newshared','newtaps'):
            selected=[r for r in report if r['rule']==rule and r['low']==10 and r['case'].startswith(tag)]
            print(rule,tag,*[sum(r[k] for r in selected) for k in ('matched','missed','near_edge','unmatched')])
    save(out/'distance.csv',report)


def control():
    # A synthetic common signal endpoint near a known filter return.
    # The mask excludes some possible interior coordinates.
    z=np.array([.00005+6028.0387j,.25+6028.0387j,.99995+6028.0387j])
    assert all(np.array_equal(clear(z,j),[False,True,False]) for j in (1,2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    control()
    audit(parser.parse_args().out)
