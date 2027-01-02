"""Exact geometry checks, using thrice the actual slope of every reading."""
from itertools import product,combinations
from collections import defaultdict
from math import gcd
from fractions import Fraction as F
slopes = [3,-3]+[3*m//r for m in (5,25) for r in (-3,-1,1,3)]
def groups_for(s1):
    points={s:set((s,i*s,j*(s-s1)) for i,j in product((0,1),repeat=2)) for s in [0]+slopes}
    vectors=sorted(set.union(*points.values()))
    assert len(vectors)==40
    by_dir=defaultdict(list)
    for p,q in combinations(vectors,2):
        diff=tuple(b-a for a,b in zip(p,q))
        d=gcd(*diff)
        vec=tuple(i//d for i in diff)
        by_dir[vec].append((p,q))
    for v,edges in by_dir.items():
        classes=[]
        for p,q in edges:
            for row in classes:
                if p in row:
                    row.add(q);break
            else:classes.append({p,q})
        loss=sum(len(t)-1 for t in classes)
        assert loss<=39
        yield v,loss,classes
def main():
    worst=(0,None); lim=(F(1),None);n=0
    for s1 in slopes:
        dirs=list(groups_for(s1))
        for others in combinations([s for s in slopes if s!=s1],3):
            dist={0,s1,*others}
            shapes=[(abs(t),abs(t-s1)) for t in others]
            assert len(set(shapes))==3
            for v,loss,classes in dirs:
                dl=sum(max(sum(a in dist for a,b,c in t)-1,0) for t in classes)
                assert dl<=7 and loss<=19
                if dl>worst[0]: worst=(dl,(s1,others,v,loss))
                if dl<loss:
                    alpha=F(10-dl,loss-dl)
                    if alpha<lim[0]:lim=(alpha,(s1,others,v,loss,dl))
                n+=1
    assert worst[0]==7 and lim[0]==F(1,4)
    print('rank-one systems',n,'max hard loss',worst,'alpha limit',lim)
if __name__=='__main__':main()
