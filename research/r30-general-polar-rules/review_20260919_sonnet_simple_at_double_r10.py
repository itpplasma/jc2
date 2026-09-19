"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent cross-check of R30_Q3_SIMPLE_AT_DOUBLE_R10's emptiness claim
(R6=...=R10=0 on q*u*(u+1)*H*L != 0). Three independent legs, none of them
a repeat of the note's own char-0 msolve call or its F_32003 saturation:

1. msolve's own output contract confirmed from `msolve --help` and two
   hand-built control systems (no real but nonempty complex solutions vs.
   truly empty over Qbar) -- the task's warning that "the default msolve
   real-root mode does not prove complex emptiness" is checked, not
   assumed.
2. A fresh msolve re-invocation with independently written serialization
   code (not the checker's own `msolve_text`).
3. An independent finite-field SATURATION check via Singular's
   `sat_with_exp`, at a prime the note never used (32003 was already used
   by the note itself; this uses a different prime) -- new evidence via a
   different modulus, not a repeat of the note's own F_32003 computation.

(A first attempt at a full characteristic-0 Groebner-basis unit-ideal test
via Singular's plain `std` on 5 variables with the 1366-term R10 generator
did not terminate in reasonable time and was abandoned in favour of the
saturation route, matching this node's own successful finite-field method.)

Run: python3 review_20260919_sonnet_simple_at_double_r10.py
"""
import contextlib
import io
import re
import runpy
import shutil
import subprocess
import tempfile
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
CHECKER = HERE / "check_four_two_simple_at_double_r10.py"


def msolve_contract_sanity():
    msolve = shutil.which("msolve")
    help_text = subprocess.run([msolve, "--help"], capture_output=True,
                                text=True).stdout
    assert "no solution in an algebraic closure" in help_text
    results = {}
    for name, payload in [
        ("no_real_nonempty_complex", "x\n0\nx^2+1\n"),
        ("truly_empty", "x\n0\nx,\nx-1\n"),
    ]:
        with tempfile.TemporaryDirectory() as tmp:
            fin = Path(tmp) / "in.ms"
            fout = Path(tmp) / "out.ms"
            fin.write_text(payload)
            subprocess.run([msolve, "-f", str(fin), "-o", str(fout), "-t", "1"],
                            capture_output=True, text=True, timeout=60)
            results[name] = fout.read_text().strip()
    ok = (results["no_real_nonempty_complex"] != "[-1]:"
          and results["truly_empty"] == "[-1]:")
    return ok, results


def singular_finite_field_saturation(polys, variables, legal_factor, prime,
                                      timeout=180):
    """Independent finite-field saturation via Singular's `sat_with_exp`
    (elim.lib) at a prime different from the note's own F_32003 run."""
    varlist = ",".join(str(v) for v in variables)
    lines = [f"ring r={prime},({varlist}),dp;"]
    gens = []
    for i, p in enumerate(polys):
        s = str(sp.expand(p)).replace("**", "^")
        lines.append(f"poly f{i} = {s};")
        gens.append(f"f{i}")
    s_h = str(sp.expand(legal_factor)).replace("**", "^")
    lines.append(f"poly h = {s_h};")
    lines.append('LIB "elim.lib";')
    lines.append("option(redSB);")
    lines.append("ideal I = " + ",".join(gens) + ";")
    lines.append("list S = sat_with_exp(I, ideal(h));")
    lines.append('print("UNIT_BEGIN");')
    lines.append("reduce(1,S[1]);")
    lines.append('print("UNIT_END");')
    lines.append('print("EXP_BEGIN");')
    lines.append("print(S[2]);")
    lines.append('print("EXP_END");')
    lines.append("quit;")
    script = "\n".join(lines)
    completed = subprocess.run(["Singular", "-q"], input=script, text=True,
                                capture_output=True, timeout=timeout)
    out = completed.stdout + completed.stderr
    unit = re.search(r"UNIT_BEGIN\s*\n\s*0\s*\nUNIT_END", out)
    exp_m = re.search(r"EXP_BEGIN\s*\n\s*(\d+)\s*\nEXP_END", out)
    return (unit is not None), (int(exp_m.group(1)) if exp_m else None), out


if __name__ == '__main__':
    ok, res = msolve_contract_sanity()
    print("msolve [-1]: contract sanity (help text + 2 controls):", ok)
    for k, v in res.items():
        print("   ", k, "->", v)

    cap = io.StringIO()
    with contextlib.redirect_stdout(cap):
        ns = runpy.run_path(str(CHECKER))
    a, q, u, x = ns['a'], ns['q'], ns['u'], ns['x']
    R, R10 = ns['R'], ns['R10']
    H = q * u + 3 * q + x + 1
    L = 2 * x + 2 * q + q * u + 4 * a * u + 4 * u + 4
    h = q * u * (u + 1) * H * L
    generators = [R[n] for n in (6, 7, 8, 9)] + [R10]

    # Fresh msolve re-invocation, independently written serialization.
    z = sp.symbols('z')
    auxiliary = sp.expand(z * h - 1)
    msolve = shutil.which('msolve')
    variables = (a, q, u, x, z)

    def serialize(expr):
        poly = sp.Poly(sp.expand(expr), *variables, domain=sp.QQ)
        parts = []
        for mono, coeff in poly.terms():
            c = int(coeff)
            term = [str(abs(c))] if c != 0 else ['0']
            for v, e in zip(variables, mono):
                if e:
                    term.append(f"{v}^{e}" if e != 1 else str(v))
            parts.append(('-' if c < 0 else '+') + '*'.join(term))
        return ''.join(parts).lstrip('+')

    payload = ("a,q,u,x,z\n0\n"
               + ",\n".join(serialize(g) for g in generators + [auxiliary])
               + "\n")
    with tempfile.TemporaryDirectory() as tmp:
        fin, fout = Path(tmp) / "in.ms", Path(tmp) / "out.ms"
        fin.write_text(payload)
        subprocess.run([msolve, "-f", str(fin), "-o", str(fout), "-t", "1"],
                        capture_output=True, text=True, timeout=180)
        msolve_replay = fout.read_text().strip()
    print("\nFresh independent msolve re-invocation, char 0, R6..R10 + aux "
          "(own serializer):", msolve_replay)

    prime = 40009
    print(f"\nRunning Singular finite-field saturation at F_{prime} "
          "(independent prime, not the note's F_32003) ...")
    sat_unit, exponent, sat_out = singular_finite_field_saturation(
        generators, (a, q, u, x), h, prime)
    print(f"  sat_h(ideal) = (1) in F_{prime}[...]:", sat_unit,
          " saturation exponent:", exponent)
    if not sat_unit:
        print(sat_out[-2000:])

    overall = ok and msolve_replay == '[-1]:' and sat_unit
    print("\nOVERALL:", "PASS" if overall else "FAIL")
