"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent cross-check of R30_Q3_C0_DOUBLE_P7_FILTER's emptiness claim.
Two independent legs, both distinct from the note's own char-0 msolve call:

1. msolve's own output contract is confirmed from `msolve --help` and two
   hand-built control systems (one with no real but nonempty complex
   solutions, one truly empty over Qbar), since the task's warning that
   "the default msolve real-root mode does not prove complex emptiness"
   must be checked, not assumed -- and a fresh msolve re-invocation (own
   serialization code, not the checker's `msolve_text`) reproduces `[-1]:`.
2. A finite-field SATURATION check via Singular's `sat_with_exp` (a
   genuinely different algorithm/engine from msolve's Groebner solver),
   at a prime NEVER used by the original note (which ran no finite-field
   check at all for this node) -- new evidence, not a repeat.

(An initial attempt at a full characteristic-0 Groebner-basis unit-ideal
test via Singular's plain `std` on 5 variables did not terminate in
reasonable time and was abandoned in favour of the saturation route below,
which mirrors the sibling R10 node's own successful finite-field method.)

Run: python3 review_20260919_sonnet_c0_double_p7.py
"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
CHECKER = HERE / "check_four_two_c0_hensel_p7.py"


def msolve_contract_sanity():
    """Confirm from msolve's own --help text AND two control systems that
    the literal string '[-1]:' means empty over the algebraic closure, not
    merely 'no real roots'."""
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
    """Independent finite-field saturation check via Singular's
    `sat_with_exp` (elim.lib), at a prime NOT used by the original note
    (which only ran a characteristic-zero msolve check for this node, no
    finite-field saturation at all -- this is new evidence, not a repeat).
    Tests reduce(1,S[1])==0, i.e. sat_{legal_factor}(ideal(polys)) = (1) in
    F_prime[variables], the same invariant test the R10 sibling note uses
    over F_32003."""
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

    import runpy
    import io
    import contextlib
    cap = io.StringIO()
    with contextlib.redirect_stdout(cap):
        ns = runpy.run_path(str(CHECKER))
    a, b, rho, C2 = ns['a'], ns['b'], ns['rho'], ns['C2']
    P, P7 = ns['P'], ns['P7']
    generators = [P[n] for n in range(2, 7)] + [P7]
    legal_factor = b * rho * (rho**2 - a)

    # Fresh msolve re-invocation with independently written serialization.
    z = sp.symbols('z')
    auxiliary = sp.expand(z * legal_factor - 1)
    msolve = shutil.which('msolve')
    variables = (C2, a, b, rho, z)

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

    payload = ("C2,a,b,rho,z\n0\n"
               + ",\n".join(serialize(g) for g in generators + [auxiliary])
               + "\n")
    with tempfile.TemporaryDirectory() as tmp:
        fin, fout = Path(tmp) / "in.ms", Path(tmp) / "out.ms"
        fin.write_text(payload)
        subprocess.run([msolve, "-f", str(fin), "-o", str(fout), "-t", "1"],
                        capture_output=True, text=True, timeout=180)
        msolve_replay = fout.read_text().strip()
    print("\nFresh independent msolve re-invocation, char 0, P2..P7 + aux "
          "(own serializer):", msolve_replay)

    # Independent finite-field saturation, at a prime the note never used
    # (it ran no finite-field check at all for this node).
    prime = 40009
    print(f"\nRunning Singular finite-field saturation at F_{prime} "
          "(independent engine, new evidence) ...")
    sat_unit, exponent, sat_out = singular_finite_field_saturation(
        generators, (C2, a, b, rho), legal_factor, prime)
    print(f"  sat_h(ideal) = (1) in F_{prime}[...]:", sat_unit,
          " saturation exponent:", exponent)
    if not sat_unit:
        print(sat_out[-2000:])

    overall = ok and msolve_replay == '[-1]:' and sat_unit
    print("\nOVERALL:", "PASS" if overall else "FAIL")
