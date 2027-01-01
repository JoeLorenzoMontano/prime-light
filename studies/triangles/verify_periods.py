"""Verify the fixed-period extension. No writes or network access."""
from pathlib import Path
from subprocess import run
import sys

root=Path(__file__).resolve().parent

if __name__=='__main__':
    full='--full' in sys.argv
    tasks=[('export_web.py',['--check']),('periods/check.py',[]),('periods/mixed.py',[]),('periods/universal.py',[]),
           ('mixed_check.py',[] if full else ['1','5','7']),('cap_check.py',[]),
           ('trace/trace.py',[] if full else ['--quick']),('controls/matched.py',[] if full else ['--quick'])]
    for path,args in tasks:
        print('Checking',path,flush=True)
        run([sys.executable,'-B',str(root/path),*args],cwd=root,check=True)
    print('Fixed-period checks passed')
