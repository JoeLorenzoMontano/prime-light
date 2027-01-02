"""Reconstitute the exact list used in the optional Lean lower-bound proof."""
from analyze import read, sample

assert __debug__
steps=sample()
for (h,c,d),(key,pos,neg) in zip(steps,read(steps),strict=True):
    assert h==key
    print(c,d,*(value for a,b,ns in pos for value in (a,b)))
