"""Exact surface-criticality controls for the resonance example.

This uses the ambient relation and its Jacobian minors, independently of
the polar-curve proof. Finite cases do not prove the quantified theorem.
"""

import subprocess


def critical_ideal_is_proper(output, *, require_x_nonzero=False):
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
    result = run.stdout.strip().splitlines()[-1]
    if result not in {"UNIT", "PROPER"}:
        raise AssertionError((result, run.stderr))
    return result == "PROPER"


cases = [
    ("positive coordinate", "x", False, False),
    ("negative quadratic", "w2+x", True, True),
    ("nonresonant c=1", "x9+x8*w+w2+x+z6", True, True),
    ("resonant c=-1/432", "x9+x8*w+w2+x-z6/432", True, True),
]

for name, output, require_x_nonzero, expected in cases:
    observed = critical_ideal_is_proper(
        output, require_x_nonzero=require_x_nonzero
    )
    assert observed == expected, (name, observed, expected)
    print(f"{name}: critical={observed}")

print("PASS exact ambient-minor controls")
