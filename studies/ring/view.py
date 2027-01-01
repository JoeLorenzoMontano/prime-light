"""Prepare viewer records and an optional offline copy."""
from pathlib import Path
import csv,json,sys
ROOT=Path(__file__).resolve().parent
def rows(filename):
    with (ROOT/(filename+'.csv')).open() as f:return list(csv.DictReader(f))
def build():
    bands=[[int(r['sites']),int(r['limit']),int(r['predicted']),int(r['actual']),float(r['estimate']),float(r['measured_at_prediction']),int(r['neighbor_below']),int(r['neighbor_above'])] for r in rows('transfer')]
    noise=[]
    for m in [24,60]:
        for lvl in [.001,.01]:
            for kind,file in [('fixed','noise'+str(m)),('fade','taper'),('tracking','noise'+str(m))]:
                sub=[r for r in rows(file) if r.get('model','fade')==kind and int(r['sites'])==m and float(r['level'])==lvl]
                assert len(sub)==6
                noise.append([m,lvl,kind,[int(r['errors_10000']) for r in sub],[int(r['matched']) for r in sub]])
    hits=[]
    for r in rows('budget'):
        hits.append([r['method'],*[int(r[k]) for k in ['first','errors_10000','errors_15000','errors_20000','errors_30000']]])
    return dict(bands=bands,noise=noise,budget=hits,repeat=[[int(r['raw_errors_10000']),int(r['faded_errors_10000'])] for r in rows('repeat')])
def source():return 'const records='+json.dumps(build(),separators=(',',':'),allow_nan=False)+';\n'
if __name__=='__main__':
    text=source()
    (ROOT/'data.js').write_text(text)
    if len(sys.argv)>1:
        page=(ROOT.parent.parent/'ring.html').read_text()
        page=page.replace('<script src="studies/ring/data.js"></script>','<script>'+text+'</script>').replace('href="index.html"','href="https://github.com/JoeLorenzoMontano/prime-light"')
        assert 'studies/ring/data.js' not in page
        Path(sys.argv[1]).write_text(page)
