"""Re-run the exact collision-prefix control after tangent-jet variations.

The variants replace (r,v) by (r+lambda*p', v+lambda*q'), which preserves
the line Jacobian and the endpoint collision of the unchanged (p,q).  The
base verifier then solves every displayed support/Jacobian row and recomputes
the order-six repair ranks for each variant.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path


HERE = Path(__file__).resolve().parent
source = (HERE / "verify_repair.py").read_text()
rline = "r = -4*(876*t**2 + 1713*t + 1052)/2641"
vline = "v = -3*(7008*t**4 + 17208*t**3 + 14392*t**2 - 571*t - 3872)/10564"
assert source.count(rline) == source.count(vline) == 1

for label, lam in (("0", "0"), ("1/7", "S.Rational(1,7)"),
                   ("1/3", "S.Rational(1,3)"), ("1", "1"),
                   ("t", "t"), ("1+t", "1+t"),
                   ("t^2", "t**2"), ("1+t^2", "1+t**2")):
    variant = source.replace(rline, rline + f" + ({lam})*S.diff(p,t)")
    variant = variant.replace(vline, vline + f" + ({lam})*S.diff(q,t)")
    variant = variant.replace(
        "assert solutions != S.EmptySet and len(solutions) == 1",
        "if solutions == S.EmptySet:\n"
        "        matrix, rhs = S.linear_eq_to_matrix(equations, variables)\n"
        "        raise SystemExit('NO_PREFIX ranks %s %s' % "
        "                         (matrix.rank(), matrix.row_join(rhs).rank()))\n"
        "    assert len(solutions) == 1")
    output = StringIO()
    try:
        with redirect_stdout(output):
            exec(compile(variant, "verify_repair.py", "exec"), {})
    except SystemExit as exc:
        output.write(str(exc))
    lines = output.getvalue().splitlines()
    if "NO_PREFIX" in lines[-1]:
        assert len(lines) == 1 and "NO_PREFIX ranks" in lines[0], (label, lines)
        print(f"lambda={label}: {lines[0]}")
    else:
        assert len(lines) == 3 and lines[-1].endswith("27 28"), (label, lines)
        print(f"lambda={label}: {lines[0]} {lines[1]} {lines[2]}")
