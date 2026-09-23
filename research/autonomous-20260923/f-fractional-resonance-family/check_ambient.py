"""Exact ambient critical-point controls for two resonant family members.

The surface relation plus all three Jacobian minors is an independent
behavioral oracle. These finite cases do not prove the all-k theorem.
"""

import subprocess


def has_interior_critical_point(output, *, require_x_nonzero):
    variables = "(x,w,z,t)" if require_x_nonzero else "(x,w,z)"
    extra = ",x*t-1" if require_x_nonzero else ""
    script = f"""
ring r=0,{variables},dp;
poly S=z2-1-4*x2*w;
poly F={output};
ideal I=S,
  diff(S,x)*diff(F,w)-diff(S,w)*diff(F,x),
  diff(S,x)*diff(F,z)-diff(S,z)*diff(F,x),
  diff(S,w)*diff(F,z)-diff(S,z)*diff(F,w){extra};
ideal G=std(I);
if (size(G)==1 && G[1]==1) {{ print("UNIT"); }}
else {{ print("PROPER"); }}
"""
    run = subprocess.run(
        ["Singular", "-q"],
        input=script,
        text=True,
        capture_output=True,
        timeout=25,
        check=True,
    )
    if "   ? " in run.stdout or run.stderr:
        raise AssertionError((run.stdout, run.stderr))
    result = run.stdout.strip().splitlines()[-1]
    if result not in {"UNIT", "PROPER"}:
        raise AssertionError((result, run.stderr))
    return result == "PROPER"


cases = [
    ("coordinate positive", "x", False, False),
    ("quadratic negative", "w2+x", True, True),
    ("k=3 constant h", "x9+x8*w+w2+x", True, True),
    ("k=3 middle d=5", "x9+x8*w+w2+x+z5", True, True),
    ("k=3 tuned resonance", "x9+x8*w+w2+x-z6/432+z4/144-z2/144", True, True),
    (
        "k=4 tuned resonance",
        "x12+x11*w+w2+x+27*z8/65536-27*z6/16384+81*z4/32768-27*z2/16384",
        True,
        True,
    ),
]

for label, output, require_x_nonzero, expected in cases:
    actual = has_interior_critical_point(output, require_x_nonzero=require_x_nonzero)
    assert actual == expected, (label, actual, expected)
    print(f"{label}: interior critical={actual}")

print("PASS independent ambient-minor controls")
