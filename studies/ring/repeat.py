"""Paired confirmation with new seeds. No changes to the fade, threshold or numerical grid."""
from stress import setup,one,get_context,write
from taper import one_taper
def repeat(seed):
    base=one(('fixed',.001,seed))
    faded=one_taper((.001,seed))
    out={'seed':seed}
    for r,pre in [(base,'raw'),(faded,'faded')]:
        for k in ['first','matched','detected','errors_10000']:out[pre+'_'+k]=r[k]
    return out
if __name__=='__main__':
    setup(60)
    with get_context('fork').Pool(3) as pool:rows=list(pool.imap(repeat,range(9001,9013)))
    write('repeat.csv',rows)
    print([(r['raw_errors_10000'],r['faded_errors_10000']) for r in rows])
