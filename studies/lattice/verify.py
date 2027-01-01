"""Read-only audit of the stored experiments and viewer."""
from pathlib import Path
import sys,subprocess
from make_view import ROOT,source
for module in ['spectra/check.py','spectra/identity.py','rays/check.py','windows/verify.py']:
    path=ROOT/module
    subprocess.run([sys.executable,'-B',path.name],cwd=path.parent,check=True)
assert source()==(ROOT/'signals.js').read_text()
print('Lattice study and viewer data OK')
