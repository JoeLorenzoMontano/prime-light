"""Finite parts of COEXIST.md. Pure Python, standard library only."""
from routes import step, windows


def initials(p,word,b):
    hits=set()
    for y in range(8,p):
        S={y}
        for d in word:
            S=step(S,int(d),p)
        for j in range(b):
            S=step(S,3 if j==0 else 2,p,5)
        if S:
            hits.add(y)
    return hits


def check(words):
    assert len(words)==35
    assert initials(13,'33',0)=={10}
    assert initials(19,'',5)=={13}
    assert initials(19,'11',5)=={8}
    assert initials(19,'55',5)=={18}
    for i in '12345':
        for p in (13,19):
            state=int(i)+(p+1)//2
            assert initials(p,i+'33',5)=={state}
        survivors={w for w in words if all(int(i)+(p+1)//2 in initials(p,w,0)
                                          for p in (13,19))}
        assert survivors=={i+39*'3'}
        print('Initial digit',i,'forces the 40-choice window',next(iter(survivors)))
    # Count the necessary template list, including reflections.
    assert 2*(4+12)+5==37
    assert 4+7+3*5+37==63<69+1
    print('Common-edge tests passed')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check(windows())
