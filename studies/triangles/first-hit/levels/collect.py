"""Reuse the audited exact-exponent collector with our new sample."""
from pathlib import Path
import sys
import importlib.util
from plan import sample,R
spec=importlib.util.spec_from_file_location('forecast_collect',Path(__file__).resolve().parent.parent/'forecast'/'collect.py')
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.sample=sample
mod.R=R
if __name__=='__main__':
    assert __debug__
    mod.build(sys.argv[1],Path(sys.argv[2]))
