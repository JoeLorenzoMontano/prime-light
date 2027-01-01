"""Check both interactive study snapshots against the numerical records, offline.

Use the source under studies/ when available, else the matching download.
No JavaScript or downloaded Python is executed. Requires NumPy.
"""
import csv
import io
import json
import math
from contextlib import ExitStack
from pathlib import Path
from statistics import median
from zipfile import ZipFile

import numpy as np

ROOT = Path(__file__).resolve().parent


def study_reader(stack, folder, download):
    """Read a study as plain UTF-8 files or in place inside its ZIP."""
    base = ROOT / "studies" / folder
    if base.is_dir():
        return lambda path: (base / path).read_text(encoding="utf8")
    archive = stack.enter_context(ZipFile(ROOT / download))
    prefix = Path(download).stem + "/"
    return lambda path: archive.read(prefix + path).decode("utf8")


def rows(read, path, **filters):
    records = csv.DictReader(io.StringIO(read(path)))
    return [r for r in records if all(r[k] == str(v) for k, v in filters.items())]


def col(records, key):
    return [float(r[key]) for r in records]


def check(actual, expected, key):
    """Compare every data field and identify the first mismatch."""
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() != expected.keys():
            raise ValueError(f"{key} has unexpected fields")
        for name, value in expected.items():
            check(actual[name], value, f"{key}.{name}")
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) != len(expected):
            raise ValueError(f"{key} should have {len(expected)} entries")
        for i, value in enumerate(expected):
            check(actual[i], value, f"{key}[{i}]")
    elif isinstance(expected, float):
        if type(actual) not in (int, float) or not math.isclose(
                actual, expected, rel_tol=1e-12, abs_tol=1e-14):
            raise ValueError(f"{key} has {actual}, expected {expected}")
    elif type(actual) is not type(expected) or actual != expected:
        raise ValueError(f"{key} has {actual}, expected {expected}")


def snapshot(path, name, expected):
    text = (ROOT / path).read_text(encoding="utf8").strip()
    declaration, sep, payload = text.partition("=")
    if not sep or declaration.strip() != f"const {name}":
        raise ValueError(f"Unexpected declaration in {path}")
    check(json.loads(payload.removesuffix(";")), expected, path)


def search_frames(read):
    runs = json.loads(read("open_search/results/locked.json"))
    check(len(runs), 12, "wall searches")
    frames = []
    for run in sorted(runs, key=lambda r: r["seed"]):
        trace = rows(read, f"open_search/results/seed-{run['seed']}.csv")
        # Initial draw followed by running champions from 17 batches of 64.
        picks = [trace[0]]
        for end in range(64, 1089, 64):
            picks.append(min(trace[:end], key=lambda r: float(r["train_rmse_hz"])))
        series = [[float(row[f"b{i}"]) for i in range(6)] for row in picks]
        series.extend(s["heights"] for s in run["stages"])
        if series[-1][0] < series[-1][-1]:
            series = [c[::-1] for c in series]
        frames.append(series)
    return frames


def sensor(read):
    records = rows(read, "open_search/results/microphone.csv", grid="wider", upper_imag=51)
    tones = rows(read, "open_search/results/listened.csv", grid="wider", trial=0)
    trace = np.array(col(rows(read, "open_search/results/trace.csv", grid="wider"), "velocity"))
    check(len(trace), 720, "sensor samples")
    # The graph shows the first trial. Noise statistics pool every trial.
    perturbation = np.random.default_rng(78000).normal(size=trace.size)
    output = []
    for amp in (0.0, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2):
        group = [r for r in records if float(r["noise"]) == amp]
        counts = [int(r["count"]) for r in group]
        errors = [float(r["test_rmse_hz"]) for r in group if r["test_rmse_hz"]]
        check(len(group), 16 if amp else 1, f"sensor trials at {amp}")
        check(len(errors), counts.count(30), f"sensor scores at {amp}")
        first = [float(r["frequency_hz"]) for r in tones if float(r["noise"]) == amp]
        samples = trace + trace.std() * amp * perturbation
        output.append(dict(amp=amp, n=len(group), matched=len(errors), minimum=min(counts),
                           maximum=max(counts), rmse=median(errors) if errors else None,
                           first=first, trace=samples[:180].tolist()))
    return output


def check_shapes(read):
    extension = rows(read, "open_search/results/extension.csv")
    volume = json.loads(read("volume/frozen.json"))
    winner = volume["winner_seed"]
    roof = next(r for r in volume["starts"] if r["seed"] == winner)
    drum = json.loads(read("drums/results/frozen.json"))["ranked"][0]
    models = [
        col(extension, "predicted_hz"),
        col(rows(read, "volume/predictions.csv", model=winner), "predicted_hz"),
        col(rows(read, "drums/results/frequencies.csv", shape="drum_1"), "predicted_hz"),
        col(rows(read, "open_search/results/predictions.csv", resolution="include_weak"),
            "prediction_hz"),
    ]
    check(list(map(len, models)), [30, 14, 14, 14], "model lengths")
    snapshot("search-data.js", "labData", dict(
        target=col(extension, "target_hz"), models=models, drum=drum["a"],
        roof=roof["params"], frames=search_frames(read), noise=sensor(read)))


def check_laws(read):
    locked = json.loads(read("laws/family/locked.json"))
    profiles = rows(read, "laws/features.csv", group="family")
    predictions = rows(read, "laws/family/predictions.csv", resolution="fine")
    family = []
    for run in locked:
        seed = run["seed"]
        row = next(r for r in profiles if r["seed"] == seed)
        metrics = {k: float(v) for k, v in row.items() if k not in ("seed", "group")}
        coefficients = run["heights"]
        if coefficients[0] < coefficients[-1]:
            coefficients = coefficients[::-1]
        errors = col([r for r in predictions if r["seed"] == seed], "error")
        check(len(errors), 14, seed)
        family.append(dict(c=coefficients, err=errors, **metrics))
    sweep = []
    tones = rows(read, "laws/sweep_tones.csv")
    for row in rows(read, "laws/sweep.csv", case="learned"):
        group = [r for r in tones if r["seed"] == row["seed"] and r["H"] == row["H"]]
        errors = col(group, "error")
        check(len(errors), 30, "sweep tones")
        n = next((i for i, e in enumerate(errors) if abs(e) > 1), len(errors))
        check(n, int(row["consecutive_under_1"]), "consecutive tones")
        sweep.append(dict(h=float(row["H"]), err=errors, n=n, contrast=float(row["contrast"])))
    check([len(family), len(sweep)], [17, 13], "speed lab slider lengths")
    snapshot("laws/observations.js", "observations", dict(family=family, sweep=sweep))


def main():
    with ExitStack() as stack:
        shape = study_reader(stack, "shape-search", "search/PrimeLight-ShapeSearch.zip")
        speed = study_reader(stack, "wave-speed", "laws/PrimeLight-WaveSpeed.zip")
        check_shapes(shape)
        check_laws(speed)
    print("Verified shape replays, predictions, sensor traces, speed profiles and height sweep.")


if __name__ == "__main__":
    main()
