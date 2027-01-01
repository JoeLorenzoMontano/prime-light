"""Assemble measured crossings for the strip viewer and optional standalone copy."""
from pathlib import Path
import csv,json,sys
ROOT=Path(__file__).resolve().parent
def rows(filename):
    with (ROOT/(filename+'.csv')).open() as f:return list(csv.DictReader(f))
def build():
    scans={}
    mirror={r['case']:float(r['weight']) for r in rows('scans')+rows('bank_A')}
    for name in ('antipode','third','three_A','five_A','asymmetric_A','wrong_angle'):
        pts=[]
        for r in rows(name):
            x,t=float(r['real']),float(r['height'])
            if 1e-5<x<1-1e-5:edge=0
            elif abs(x)<=1e-5 or abs(1-x)<=1e-5:edge=1
            else:continue
            pts.append([round(x,9),round(t,9),edge])
        scans[name]=[mirror[name.removesuffix('_A')],pts]
    cells=[[int(r[k]) for k in ('cells','order','matched_001','matched_1e5')] for r in rows('cells')]
    pair=[]
    for level in [0,1e-8,1e-7,1e-6,1e-5,1e-4]:
        data=[r for r in rows('pair') if float(r['rms'])==level]
        outside=[r for r in data if r['candidate'] in ('left','right')]
        inside=[r for r in data if r['candidate'] in ('above','below')]
        pair.append([sum(int(r['first_inside']) for r in outside),
                     sum(int(r['both_inside_close']) for r in outside),
                     sum(int(r['both_inside_close']) for r in inside)])
    return dict(scans=scans,cells=cells,pair=pair)
def source():return 'const records='+json.dumps(build(),separators=(',',':'),allow_nan=False)+';\n'
if __name__=='__main__':
    data=source()
    (ROOT/'data.js').write_text(data)
    if len(sys.argv)>1:
        doc=(ROOT.parent.parent/'echo.html').read_text()
        doc=doc.replace('<script src="studies/echo/data.js"></script>','<script>'+data+'</script>').replace('href="index.html"','href="https://github.com/JoeLorenzoMontano/prime-light"')
        assert 'studies/echo/data.js' not in doc
        Path(sys.argv[1]).write_text(doc)
