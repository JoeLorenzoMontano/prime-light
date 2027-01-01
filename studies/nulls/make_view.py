"""Bundle the study data for the static viewer. Optional self-contained export."""
import json,sys,csv
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
def read(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)
def build():
    h=read('direct/heights')
    p=read('direct/extended')
    c={}
    for label in ['base','up','down']:
        e,w=read('gradient/coefficients'+('' if label=='base' else '_'+label)).T
        d=e[1:]-.25
        c[label]=np.column_stack([np.r_[.5-.25*np.sum(w/(e-.25)),w[1:]*e[1:]/d],np.r_[0,d]]).tolist()
    cand=read('offaxis/fine')
    return dict(height=h[:,1:5].tolist(),signal=np.round(p[:,1:],10).tolist(),branches=c,
           phases=cand[:,:3].tolist(),cal=read('direct/calibration')[:,2].mean())
if __name__=='__main__':
    blob='const labData='+json.dumps(build(),separators=(',',':'),allow_nan=False)+';\n'
    (root/'signals.js').write_text(blob)
    if len(sys.argv)>1:
        page=(root.parent.parent/'nulls.html').read_text()
        doc=page.replace('<script src="studies/nulls/signals.js"></script>','<script>'+blob+'</script>')
        doc=doc.replace('href="index.html"','href="https://github.com/JoeLorenzoMontano/prime-light"').replace('href="studies/nulls/README.md"','href="https://github.com/JoeLorenzoMontano/prime-light/tree/main/studies/nulls"')
        Path(sys.argv[1]).write_text(doc)
