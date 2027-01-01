"""Check all three numerical paths and the web snapshot."""
from pathlib import Path
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import subprocess,sys,json
import numpy as np
from make_view import build
root=Path(__file__).resolve().parent
for module in ['direct','offaxis','gradient']:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root/module,check=True)
def tab(name):
    return np.genfromtxt(root/(name+'.csv'),names=True,dtype=None,encoding='utf8',delimiter=',')
a=tab('gradient/calibrations')
base=a[a['shape']=='base']
assert len(base)==3 and np.all(base['cluster']==8) and np.all(base['later_deep']==22)
assert max(abs(base['a']-.25))<1e-8
bent=a[(a['shape']!='base')&(a['status']=='ok')]
assert len(bent)==4 and np.all(bent['later_deep']==0)
dips=tab('gradient/calibrated_dips')
g=tab('gradient/targets')['gamma']
assert max(abs(dips[dips['shape']=='base']['t']-g))<1e-8
snapshot=json.loads((root/'signals.js').read_text().split('=',1)[1].strip().rstrip(';'))
fresh=build()
for key in ['height','phases','signal','cal']:
    np.testing.assert_allclose(snapshot[key],fresh[key],atol=1e-13,rtol=1e-12)
for key in fresh['branches']:
    np.testing.assert_allclose(snapshot['branches'][key],fresh['branches'][key],atol=1e-13,rtol=1e-12)
print('All three reflection studies and web data passed')
