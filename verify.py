"""Local, read-only checks for the web assets and stored numerical results."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import os
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np


class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if not value or key not in ('href', 'src'):
                continue
            url = urlsplit(value)
            if url.scheme or url.netloc or not url.path:
                continue
            target = ROOT / unquote(url.path)
            if not target.exists():
                raise FileNotFoundError(target)


def run(folder, *args):
    return subprocess.run([sys.executable, '-B', *args], cwd=ROOT / folder,
                          check=True, text=True, capture_output=True).stdout


def main():
    for page in ROOT.glob('*.html'):
        Links().feed(page.read_text(encoding='utf8'))
    for kit in ROOT.glob('*/*.zip'):
        with zipfile.ZipFile(kit) as archive:
            if archive.testzip() is not None:
                raise ValueError(f'Bad ZIP member in {kit}')
    print('Web files and downloads OK')
    print(run('cusp', 'run_lab.py').strip())
    print(run('bench', 'bench.py', 'pilot', 'pilot.csv').strip())
    nominal = run('bench', 'bench.py', 'full', 'full.csv')
    if 'Within 25 Hz for all four' not in nominal:
        raise ValueError(nominal)
    print(nominal.strip())
    results = np.loadtxt(ROOT / 'cusp' / 'inverse-tests.csv', skiprows=1, delimiter=',')
    if results.shape != (400, 10) or not np.isfinite(results).all():
        raise ValueError('Incomplete trial data')
    for sigma, target in [(0, .49), (1, 1.61), (5, 6.79), (15, 19.20)]:
        group = results[results[:, 1] == sigma]
        stat = np.median(np.max(np.abs(group[:, -2:]), axis=1))
        if len(group) != 100 or abs(stat - target) > .005:
            raise ValueError(f'Unexpected median for {sigma} Hz noise')
        print(f'Noise {sigma} Hz, median worst held-out error {stat:.2f} Hz')
    print('All checks passed')


if __name__ == '__main__':
    main()
