"""Local, read-only checks for the web assets and stored numerical results."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import os
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
for thread_var in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[thread_var] = '1'
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['PYTHONUTF8'] = '1'
import numpy as np

STUDIES = {
    'search/PrimeLight-ShapeSearch.zip': 'studies/shape-search',
    'laws/PrimeLight-WaveSpeed.zip': 'studies/wave-speed',
}
DOWNLOADS = {
    'search/extension.csv': 'studies/shape-search/open_search/results/extension.csv',
    'search/microphone.csv': 'studies/shape-search/open_search/results/microphone.csv',
    'laws/features.csv': 'studies/wave-speed/laws/features.csv',
    'laws/sweep.csv': 'studies/wave-speed/laws/sweep.csv',
}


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
                          check=True, encoding='utf-8', capture_output=True).stdout


def compare_text(data, path):
    # A checkout may use different line endings than the frozen download.
    if data.replace(b'\r\n', b'\n') != path.read_bytes().replace(b'\r\n', b'\n'):
        raise ValueError(f'Download disagrees with {path.relative_to(ROOT)}')


def check_downloads():
    for kit in ROOT.glob('*/*.zip'):
        with zipfile.ZipFile(kit) as archive:
            if archive.testzip() is not None:
                raise ValueError(f'Bad ZIP member in {kit}')
    for filename, folder in STUDIES.items():
        with zipfile.ZipFile(ROOT / filename) as archive:
            members = {i.filename for i in archive.infolist() if not i.is_dir()}
            prefix = Path(filename).stem + '/'
            if not {prefix + f for f in ('README.md', 'verify.py', 'requirements.txt')} <= members:
                raise ValueError(f'Incomplete download {filename}')
            for name in sorted(members):
                if not name.startswith(prefix) or '..' in Path(name).parts:
                    raise ValueError(f'Unexpected archive path {name}')
                compare_text(archive.read(name), ROOT / folder / name[len(prefix):])
            print(f'Checked {len(members)} files in {filename}')
    for download, source in DOWNLOADS.items():
        compare_text((ROOT / download).read_bytes(), ROOT / source)


def check_studies():
    for folder, args in [
        ('.', ['check_site_data.py']),
        ('bench', ['-m', 'unittest', '-v', 'test_controls']),
        ('studies/three-walls', ['-m', 'unittest', '-v', 'test_three_walls']),
        ('studies/shape-search', ['verify.py']),
        ('studies/wave-speed', ['verify.py']),
    ]:
        print(f'Checking {folder}', flush=True)
        subprocess.run([sys.executable, '-B', *args], cwd=ROOT / folder, check=True)


def main():
    for page in ROOT.glob('*.html'):
        Links().feed(page.read_text(encoding='utf8'))
    check_downloads()
    print('Web files and downloads OK')
    print(run('cusp', 'run_lab.py').strip())
    for trace, expected in [('pilot.csv', 15.836), ('double.csv', 11.141)]:
        pilot = run('bench', 'bench.py', 'pilot', trace)
        value = next(float(line.split()[1]) for line in pilot.splitlines()
                     if line.startswith('Frequency '))
        if 'Unreliable fit' in pilot or not np.isclose(value, expected, atol=.001, rtol=0):
            raise ValueError(pilot)
        print(pilot.strip())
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
    check_studies()
    print(run('studies/nulls', 'verify.py').strip())
    print(run('studies/lattice', 'verify.py').strip())
    print(run('studies/ring', 'verify.py').strip())
    print(run('studies/echo', 'verify.py').strip())
    print(run('studies/echo/blind', 'verify.py').strip())
    print(run('studies/groups', 'verify.py').strip())
    print(run('studies/groups', 'periods.py').strip())
    print(run('studies/groups', 'counters.py').strip())
    print(run('studies/reach', 'robustness.py').strip())
    print(run('studies/reach', 'view.py', '--check').strip())
    print(run('studies/sixes', 'verify.py', '--quick').strip())
    print(run('studies/triangles', 'verify.py').strip())
    print(run('studies/triangles','verify_periods.py').strip())
    print(run('studies/triangles/angles', 'scan.py', '--quick').strip())
    print(run('studies/triangles/angles', 'runs.py', '--quick').strip())
    print(run('studies/triangles/angles', 'export.py', '--check').strip())
    print(run('studies/triangles/occupancy', 'verify_six.py').strip())
    print(run('studies/triangles/occupancy', 'scale.py').strip())
    for check in ('verify_joint.py','verify_central.py','verify_branches.py','verify_tree.py'):
        print(run('studies/triangles/expansion', check).strip().splitlines()[-1])
    for check in ('verify_paths.py', 'verify_gaps.py', 'verify_tree.py'):
        print(run('studies/triangles/center', check).strip().splitlines()[-1])
    for check in ('minimum.py', 'verify_edge.py'):
        print(run('studies/triangles/branches', check).strip().splitlines()[-1])
    for args in [('rows.py',), ('kernel.py',), ('controls.py',), ('density.py','--limit','1000000'),
                 ('precision.py',), ('analyze.py',)]:
        print(run('studies/triangles/frequencies', *args).strip().splitlines()[-1])
    for check in ('routes.py','total.py','coexist.py','lower.py','switch.py','witness.py'):
        print(run('studies/triangles/paths',check).strip().splitlines()[-1])
    for check in ('scales.py','local.py','wide.py'):
        print(run('studies/triangles/bridge',check).strip().splitlines()[-1])
    print(run('studies/triangles/branches/four/extension','certificate.py').strip())
    print('All checks passed')


if __name__ == '__main__':
    main()
