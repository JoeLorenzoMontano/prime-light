"""Build and replay a Lean report from one file of (step, starts) rows.

Run with Lean 4.19 on PATH. Pass the directory containing the already-built
Eighteen.olean, Fast.olean, Fast.so and AllTen.olean as --build. Use a fresh
scratch directory as --work. All mathematical checks are in Genuine.lean.
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from os import environ
from pathlib import Path
from shutil import copyfile
from subprocess import run

def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--build", type=Path, required=True)
    p.add_argument("--work", type=Path, required=True)
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--rows", type=int, default=128)
    args = p.parse_args()
    if args.rows < 1 or args.jobs < 1:
        p.error("rows and jobs must be positive")
    raw = args.input.read_bytes().decode('ascii').removesuffix('\n').split('\n')
    counts = []
    for j, line in enumerate(raw, 1):
        nums = list(map(int, line.split(' ')))
        if len(nums) < 2 or len(nums) % 2 or ' '.join(map(str, nums)) != line:
            p.error(f"invalid line {j}")
        counts.append(len(nums)//2 - 1)
    totals = len(raw), sum(counts), sum(x*(x-1) for x in counts), sum(x > 0 for x in counts)
    expected = ' '.join(map(str,totals))
    work, build = args.work.resolve(), args.build.resolve()
    work.mkdir(parents=True)
    copyfile(Path(__file__).with_name("Genuine.lean"), work/'Genuine.lean')
    def compile_module(module):
        run(["lean", "-j1", "-DwarningAsError=true", f"--load-dynlib={build/'Fast.so'}",
             "-o", f"{module}.olean", str(work/f"{module}.lean")], check=True,
            cwd=work, env={**environ, "LEAN_PATH":f"{work}:{build}"})
        print(f"{module} OK", flush=True)
    compile_module('Genuine')
    modules = []
    for i, lo in enumerate(range(0, len(raw), args.rows)):
        name = f"GenuinePart{i}"
        modules.append(name)
        (work/f'{name}.txt').write_text('\n'.join(raw[lo:lo+args.rows])+'\n')
        (work/f'{name}.lean').write_text(f'''import Genuine
namespace PrimeLight.GenuineData
open PrimeLight.Genuine
def rows{i} : List Row := decode (include_str "{name}.txt")
theorem ok{i} : rows{i}.all checkRow = true := by native_decide
end PrimeLight.GenuineData
''')
    imports = '\n'.join('import '+name for name in modules)
    sample = ' ++ '.join(f'rows{i}' for i in range(len(modules)))
    oks = ', '.join(f'ok{i}' for i in range(len(modules)))
    (work/'GenuineReport.lean').write_text(f'''{imports}
namespace PrimeLight.GenuineData
open PrimeLight.Genuine
def sample : List Row := {sample}
theorem result : Report sample {expected} :=
  of_checks (by simp only [sample, List.all_append, {oks}, Bool.and_true]) (by native_decide)
#print axioms result
end PrimeLight.GenuineData
''')
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(compile_module, modules))
    compile_module('GenuineReport')
    print('Scales, hits, ordered pairs, covered', expected)

if __name__ == "__main__":
    main()
