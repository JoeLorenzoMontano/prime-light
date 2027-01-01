"""Run the archived study's test suites. No web or remote computation required."""
import os,sys,subprocess
from pathlib import Path
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[name]='1'
for path in ['laws','lawcheck','homogeneous','optics']:
    subprocess.run([sys.executable,'-m','unittest','discover','-v'],cwd=Path(__file__).parent/path,check=True)
