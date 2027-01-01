"""Compile data for the compact offline viewer from score tables."""
import json,sys
from score import ROOT, rows
from summarize import STEPS, SCHEMES


def source():
    allrows=rows(ROOT/'sweep.csv')
    tests={}
    for group in ('gain','highshared','hightaps'):
        tests[group]={}
        for scheme in SCHEMES:
            trials=[r for r in allrows if r['group']==group and r['scheme']==scheme]
            if not trials:
                continue
            counts=[]
            for t in STEPS:
                entries = [r for r in trials if int(r['millionths'])==t]
                counts.append([sum(int(e[k]) for e in entries) for k in ('matched','edge','displaced')])
            tests[group][scheme]=counts
    positions={r['case'].split('_')[0]:int(r['matched']) for r in rows(ROOT/'results.csv')
               if int(r['low'])==10 and int(r['high'])==6500 and r['rule']=='paired'
               and r['case'].startswith(('m1','m2','tri','fold','split','skew'))}
    check={rule:[sum(int(e[k]) for e in rows(ROOT/'distance.csv')
                 if e['rule']==rule and e['low']=='10') for k in ('matched','missed','near_edge')]
                 for rule in ('single','paired','guarded_single','guarded_pair')}
    obj=dict(steps=STEPS,tests=tests,positions=positions,check=check)
    return 'const experiment='+json.dumps(obj,separators=(',',':'))+';\n'


if __name__=='__main__':
    data=source()
    (ROOT/'viewer.js').write_text(data)
    if len(sys.argv)>1:
        html=(ROOT.parents[2]/'blind.html').read_text()
        html=html.replace('<script src="studies/echo/blind/viewer.js"></script>','<script>'+data+'</script>')
        html=html.replace('href="index.html"','href="https://github.com/JoeLorenzoMontano/prime-light"')
        assert 'blind/viewer.js' not in html
        from pathlib import Path
        Path(sys.argv[1]).write_text(html)
