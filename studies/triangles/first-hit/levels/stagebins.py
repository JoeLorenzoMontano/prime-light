"""Turn the raw trace into one certified interval per retained position."""
import sys
from pathlib import Path
from plan import sample
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'survival'))
from mesh import FORMS, RES, bin_index


def convert(lines):
    assert __debug__ and RES == 512
    steps={h:(c,d) for h,c,d in sample()}
    for line in lines:
        h,a,*rest=map(int,line.split())
        if not rest:
            continue
        b,*ps=rest
        c,d=steps[h]
        assert len(ps)==10
        times=[bin_index((m*a-3*r*d)**2+3*(m*b+r*c)**2,p) if p else RES+1
               for (m,r),p in zip(FORMS,ps)]
        print(h,a,b,*times)


if __name__=='__main__':
    with open(sys.argv[1]) as raw:
        convert(raw)
