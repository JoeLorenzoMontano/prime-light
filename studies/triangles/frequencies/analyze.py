"""Rebuild the planned crossings, match controls and export the lab's numerical data."""
import argparse
import csv
import json
from sweep import np, HERE, SPECTRA, GRIDS, LIMIT, run, slots
from predict import pair, data
from scores import echo

OUT = HERE.parents[2]/'frequency-data.js'
LABELS = {1:'triangle', 5:'remaining', 7:'m7'}
BOUNDS = (1000,5000,10000)


def cases():
    prime=np.ones(10001,bool)
    prime[:2]=False
    for i in range(2,101):
        if prime[i]:
            prime[i*i::i]=False
    p=np.arange(13,10001,6)
    p=p[prime[p]]
    # Independently label each split prime using a grid representation.
    points={}
    for x in range(1,101):
        for y in range(1,58):
            n=x*x+3*y*y
            if 7<n<=10000 and prime[n]:
                assert n not in points
                points[n]=(x,y)
    assert set(p)==set(points)
    actual={}
    for m in (5,7):
        table=slots(m)
        actual[m]=np.array([(points[n][0]%m,points[n][1]%m) in table for n in p])
        assert np.array_equal(actual[m],np.isin(p%m,[2,3] if m==5 else [3,5,6]))
    return p,actual


def report(g,heights,zz,wide,comb,p,labels):
    scores={'riemann':echo(zz,p)}
    stats={}
    for m,y in heights.items():
        i,j=pair(y,comb)
        assert len(j)==len(comb)
        u=np.delete(y,i)
        ref=data(LABELS[m],g)
        a,b=pair(u,ref)
        assert len(a)==len(ref)
        hits=len(pair(y,zz)[0])
        assert hits==(1000 if m==1 else 0)
        if m==1:
            assert len(u)==len(a)
        print(g,m,'max errors (comb, previous)',max(abs(y[i]-comb[j])),max(abs(u[a]-ref[b])))
        stats[str(m)]=dict(count=len(y),comb=len(j),previous=len(a),riemann=hits)
        scores[m]=echo(u,p)
        if m>1:
            # Extra comparisons decided after the main tests.
            scores['first'+str(m)]=echo(u[:1000],p,float(u[999]))
            scores['wide'+str(m)]=echo(wide[:len(u)],p,float(wide[len(u)-1]))
    by_scale={}
    for m,truth in labels.items():
        errs={}
        for k in ('riemann',1,m,12-m,'first'+str(m),'wide'+str(m)):
            wrong=(scores[k]<0)!=truth
            errs[str(k)]=[int(wrong[p<=n].sum()) for n in BOUNDS]
        errs['majority']=[int(min(sum(truth[p<=n]),sum(~truth[p<=n]))) for n in BOUNDS]
        misses=p[(scores[m]<0)!=truth]
        by_scale[str(m)]=dict(errors=errs,first=int(misses[0]))
    return dict(matches=stats,tests=by_scale),scores


def analyze(write):
    # All six sweeps are complete before reading any reference or labels.
    raw={g:{m:run(g,m) for m in LABELS} for g in GRIDS}
    zz=np.loadtxt(SPECTRA/'zeros.csv',delimiter=',',skiprows=1)[:,1]
    wide=np.loadtxt(SPECTRA/'wide.csv',skiprows=1)
    assert len(zz)==1000 and np.allclose(wide[:1000],zz,atol=1e-6,rtol=0)
    comb=np.arange(.5,LIMIT)*np.pi/np.log(2)
    comb=comb[(comb>10)&(comb<LIMIT)]
    p,labels=cases()
    record,scores=report('A',raw['A'],zz,wide,comb,p,labels)
    other,control=report('B',raw['B'],zz,wide,comb,p,labels)
    assert record==other
    for m in LABELS:
        err=max(abs(raw['A'][m]-raw['B'][m]))
        print('A/B',m,'max crossing delta',err)
        assert err<1e-6
    for k,x in scores.items():
        assert np.array_equal(x<0,control[k]<0)
    print('max score delta',max(max(abs(x-control[k])) for k,x in scores.items()))
    record['sample']=[int(sum(p<=n)) for n in BOUNDS]
    print(record)
    with (HERE/'neighbors.csv').open() as f:
        nearby=[[int(x['n']),float(x['contribution'])] for x in csv.DictReader(f)]
    spec=[x[x<50].round(7).tolist() for x in [zz,*raw['A'].values(),comb]]
    values=np.column_stack([p,scores['riemann'],scores[5],scores[7]])
    assert np.all(np.abs(values[:,1:])>.00005)
    lab=dict(lines=spec,examples=[[int(n),round(x,4),round(y,4),round(z,4)]
                                for n,x,y,z in values.tolist()],nearby=nearby)
    js='const frequencyData='+json.dumps(lab,separators=(',',':'))+';\n'
    saved=json.dumps(record,indent=2)+'\n'
    if write:
        (HERE/'results.json').write_text(saved)
        OUT.write_text(js)
    else:
        assert json.loads((HERE/'results.json').read_text())==record
        saved_lab=json.loads(OUT.read_text().split('=',1)[1].strip().rstrip(';'))
        assert all(np.allclose(a,b,rtol=0,atol=2e-7) for a,b in zip(lab['lines'],saved_lab['lines']))
        assert np.allclose(lab['examples'],saved_lab['examples'],rtol=0,atol=.00011)
        assert lab['nearby']==saved_lab['nearby']


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true')
    analyze(cli.parse_args().write)
