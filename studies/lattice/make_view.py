"""Build the public lab data and optionally a self-contained viewer."""
import json,sys,csv
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
def read(name):
    with (ROOT/'spectra'/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def build():
    def arr(k):return np.loadtxt(ROOT/'spectra'/(k+'_A.csv'),skiprows=1)
    s=read('sweep')
    stats=[ [r['window'],int(r['limit']),int(r['total_tones']),round(float(r['wide_limit']),2),r['method'],
             int(r['first']),int(r['errors_5000']),int(r['errors_10000'])] for r in s if r['method'] in ('coded','wide')]
    scan=np.loadtxt(ROOT/'spectra'/'comparison.csv',delimiter=',',skiprows=1)
    base=[arr(k)[:25].tolist() for k in ('square','triangle','shared')]
    waves=[arr(k).round(10).tolist() for k in ('shared','square_only','triangle_only','p12','p8','m8','m24','p24')]
    return dict(waves=waves,scores=scan[:,:].round(6).tolist(),stats=stats,tones=base,
                prediction=np.column_stack([arr('predicted'),arr('challenge')]).tolist())
def source():
    return 'const lab='+json.dumps(build(),separators=(',',':'),allow_nan=False)+';\n'
if __name__=='__main__':
    blob=source()
    (ROOT/'signals.js').write_text(blob)
    if len(sys.argv)>1:
        page=(ROOT.parent.parent/'lattice.html').read_text()
        doc=page.replace('<script src="studies/lattice/signals.js"></script>','<script>'+blob+'</script>')
        doc=doc.replace('href="index.html"','href="https://github.com/JoeLorenzoMontano/prime-light"')
        assert 'studies/lattice/signals.js' not in doc
        Path(sys.argv[1]).write_text(doc)
