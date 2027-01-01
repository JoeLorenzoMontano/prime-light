"""Produce the offline interactive viewer from the held-out measurements."""
import csv,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent


def source():
    def rows(name):
        with (ROOT/'archive'/name).open() as f:
            return list(csv.DictReader(f))
    data=[]
    for a,b in zip(rows('forty.csv'),rows('bits_forty.csv')):
        assert a['n']==b['n']
        data.append([int(a['n']),int(b['path']),round(float(a['estimate']),6),round(float(a['point']),6)])
    return 'const readings='+json.dumps(data,separators=(',',':'))+';\n'


if __name__=='__main__':
    data=source()
    (ROOT/'viewer.js').write_text(data)
    if len(sys.argv)>1:
        html=(ROOT.parents[1]/'groups.html').read_text()
        html=html.replace('<script src="studies/groups/viewer.js"></script>','<script>'+data+'</script>')
        html=html.replace('href="index.html"','href="https://github.com/JoeLorenzoMontano/prime-light"')
        assert 'groups/viewer.js' not in html
        Path(sys.argv[1]).write_text(html)
