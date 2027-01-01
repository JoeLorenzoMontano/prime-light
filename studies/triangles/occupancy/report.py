"""Audit the fixed forecasts. Run via verify.py, or pass the output of enumerate.cpp."""
from pathlib import Path
import argparse
import csv
import json
import io
import math
import numpy as np
from model import GAPS,WINDOWS,SCREENS,constants,absolute,forecast,primes,roots,linear

BASE=Path(__file__).resolve().parent
MOD42=[19,13,31,31,13,19]
TEST_PRIMES=primes(max(SCREENS))[2:].tolist()


def norm(s,g,j):
    return (s*s+3*(g-2+4*j)**2)//4


def check_old(records):
    g,s,k,t=records
    p=norm(s,g,0)
    use=(p>240_000_000)&(norm(s,g,1)<=1_200_000_000)&(t>=2)
    archive=BASE.parent/'angles'
    assert sorted(p[use].tolist())==json.loads((archive/'starts.json').read_text())
    assert np.sum(use&(t>=3))==65 and np.sum(use&(k>=3))==223
    print('All 1533 earlier consecutive starts, 223 prime guesses and 65 next-prime hits reproduced.')


def score(yes,prediction):
    assert np.all((prediction>=0)&(prediction<1))
    return float(np.log2(np.where(yes,prediction,1-prediction)).sum())


def summarize(a,g,c,expected):
    _,s,k,t=a
    r=norm(s,g,2)
    y=k>=3
    assert np.all((t>=1)&(t<=k)&(k>=2)&(k<=6))
    assert np.all((r%6==1)&(4*r==s*s+3*(g+6)**2))
    assert np.all(s[1:]>s[:-1])
    assert np.all((k<6)|((s%7==0)&(g%7==6)))
    assert np.all((k<3)|(r%7!=0))
    tuples,line,survival=c
    grid=tuples[3]/tuples[2]
    row=dict(g=g,gap=6*g,pairs=len(s),pass7=int(np.sum(r%7!=0)),adjacent_prime=int(np.sum((t>=2)&y)))
    for j in range(2,7):
        row['atleast'+str(j)]=int(np.sum(k>=j))
        row['next'+str(j)]=int(np.sum(t>=j))
        row['model'+str(j)]=expected[j]
    keep=np.ones(len(s),bool)
    rate=1/np.log(r)
    for b in SCREENS:
        for l in TEST_PRIMES:
            if l<=b:
                keep&=r%l!=0
        assert np.all(keep|~y)
        prefix='b'+str(b)+'_'
        row[prefix+'eligible']=int(keep.sum())
        for key,v in [('base',3/math.prod(1-1/l for l in TEST_PRIMES if l<=b)),
                      ('line',line/survival[b][0]),('grid',grid/survival[b][1])]:
            prob=np.where(keep,v*rate,0.)
            row[prefix+key]=float(prob.sum())
            row[prefix+key+'_log']=score(y,prob)
    return row


def aggregate(rows):
    n=sum(row['pairs'] for row in rows)
    total=lambda key:sum(row[key] for row in rows)
    scores=[]
    for b in SCREENS:
        key='b'+str(b)+'_'
        d=dict(screen=b,eligible=total(key+'eligible'))
        for model in ('base','line','grid'):
            d[model]=round(total(key+model),3)
            d[model+'_bits']=round((total(key+model+'_log')-total(key+'base_log'))/n,11)
        d['vs_line']=round((total(key+'grid_log')-total(key+'line_log'))/n,11)
        scores.append(d)
    grouped=[]
    for g in range(7):
        r=[x for x in rows if x['g']%7==g]
        grouped.append([sum(x['pairs'] for x in r),sum(x['pass7'] for x in r)])
    selected=[next(x for x in rows if x['g']==g) for g in (3,6)]
    rates=[x['atleast3']/x['pairs'] for x in selected]
    return dict(counts=[total('atleast'+str(k)) for k in range(2,7)],
                adjacent=[total('next'+str(k)) for k in range(2,7)],
                adjacent_prime=total('adjacent_prime'),residues=grouped,scores=scores,
                ratio=round(rates[0]/rates[1],8))


def report(data):
    g,s,k,t=data
    assert np.all(g[1:]>=g[:-1]) and set(g)==set(GAPS)
    check_old(data)
    cs=constants()
    table=[]
    chains=[]
    summaries=forecast()
    p=norm(s,g,0)
    assert p.min()>240000000 and p.max()<=WINDOWS[-1]
    lo_ix=np.searchsorted(g,GAPS)
    hi_ix=np.searchsorted(g,GAPS,side='right')
    for stage,row in enumerate(summaries):
        lo,hi=row['low'],row['high']
        exp=absolute(lo,hi,cs)
        stats=[]
        for l,r,d in zip(lo_ix,hi_ix,GAPS):
            start,end=np.searchsorted(p[l:r],[lo,hi],side='right')+l
            rec=summarize(data[:,start:end],d,cs[d],exp[d])
            stats.append(rec)
            table.append(dict(stage=stage,**{q:round(v,8) if isinstance(v,float) else v for q,v in rec.items()}))
        row.update(aggregate(stats))
        assert row['counts'][0]==np.sum((p>lo)&(p<=hi))
        idx=np.flatnonzero((p>lo)&(p<=hi)&(k==6))
        assert len(idx)==row['counts'][-1]
        for i in idx:
            d,u=int(g[i]),int(s[i])
            line=[norm(u,d,j) for j in range(6)]
            assert [x%42 for x in line]==MOD42
            assert norm(u,d,-1)%49==norm(u,d,6)%49==0
            chains.append(dict(stage=stage,g=d,s=u,adjacent=int(t[i]),
                               **{'p'+str(j):v for j,v in enumerate(line)}))
        print('Range',lo,hi,'counts',row['counts'],'ratio',row['ratio'],'next',row['adjacent'])
    return summaries,table,chains


def csv_text(rows):
    buf=io.StringIO()
    out=csv.DictWriter(buf,fieldnames=rows[0].keys(),lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    return buf.getvalue()


def validate(path,write=False,quick=False):
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    data=np.fromfile(path,dtype=np.int64,sep=' ').reshape(-1,4).T
    if quick:
        check_old(data)
        return
    summaries,table,chains=report(data)
    for name,txt in [('summary.json',json.dumps(summaries,indent=2)+'\n'),
                     ('by_gap.csv',csv_text(table)),('sixes.csv',csv_text(chains))]:
        if write:
            (BASE/name).write_text(txt)
        else:
            assert (BASE/name).read_text()==txt, name
    print('Archived forecasts and observations', 'saved.' if write else 'verified.')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('records',type=Path)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--quick',action='store_true')
    args=parser.parse_args()
    validate(args.records,args.write,args.quick)
