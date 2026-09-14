#!/usr/bin/env python3
"""cascade.py: exact elimination by pole order for the collapsed residual systems.

The residual system (laurent_flint.build_residual_system) is a list of
coefficient equations, one per (row l, v-power j).  The chart systems are
triangular in the pole order: at the most negative v-power still present one
new unknown is forced.  This tool does exactly that, and nothing else:

  step: take the most negative v-power p with a nonzero equation left;
    (a) radical pivot:  an equation  c * U * x^e  with c a nonzero rational, U a
        monomial in the units and x a non-unit unknown  =>  x = 0;
    (b) linear pivot:   an equation  A x + B  with x absent from B and A = c * U
        as above  =>  x = -B/A  (substituted as  A^d E'(x) -> sum_e P_e (-B)^e
        A^(d-e), a polynomial: multiplying an equation by a unit changes nothing);
    (c) otherwise stop and print the equations left at p and the unknowns left.
    (d) optional (--resultant), tried only when (a)/(b) fail everywhere: two
        live equations E1, E2 whose non-unit unknowns are the same pair {x, y}
        (units may occur in their coefficients) with Res_y(E1, E2) = c * U * x^e
        => x = 0.  Valid because Res_y(E1,E2) = P E1 + Q E2 lies in the ideal
        (E1, E2), so it vanishes wherever E1 = E2 = 0; with U nonzero, x = 0.
        This is the two-equation "cube-face" step of s-coordinate-reduction.md
        section 7 (the pair 5w4^4+36w4^2x8+54x8^2, w4 x8(w4^2+9x8)).
  end: an equation  c * U  (nonzero rational times a unit monomial; U = 1 is a
       nonzero constant) is a contradiction: the system has no solution with the
       units nonzero.  If every equation has been reduced to 0 the remaining
       unknowns are free and the system is NOT empty.

Units: kappa by default (kappa != 0 is a hypothesis of the shifted chart), plus
whatever --units names; a unit is an unknown assumed nonzero.  A transcript
that ends in a contradiction proves: "the fixed system for this (m, n) has no
solution with the listed units nonzero", and nothing more.

Certificate: the JSON transcript (steps with equation ids (row, v-power), pivot
type, unknown, exponent / coefficient / value).  It is re-verified from the
system definition with SymPy only by check_cascade.py.

msolve is used only as a probe on a stalled residual (<1 MB, 60 s, mod 32003,
-g 2); a probe is not a proof and is labelled as such.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import math
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly

sys.path.insert(0, str(Path(__file__).resolve().parent))
from laurent_flint import (  # noqa: E402
    LaurentRing,
    build_residual_system,
    generic_problem,
    msolve_text,
    preset_m3_collapsed,
)

HERE = Path(__file__).resolve().parent
LEGACY = HERE.parent / "collapsed_endgame_m3.py"
DEFAULT_DATA = Path.home() / "data" / "jc2-scratch" / "m3" / "cascade"


# --------------------------------------------------------------------------
# small helpers on fmpq_mpoly
# --------------------------------------------------------------------------
def fq(c) -> Fraction:
    if isinstance(c, Fraction):
        return c
    c = fmpq(c)
    return Fraction(int(c.p), int(c.q))


def poly_str(poly: fmpq_mpoly, names, maxterms=None) -> str:
    """Human/SymPy-readable string with explicit '*' and '**'."""
    out = []
    for i, (mon, co) in enumerate(poly.terms()):
        if maxterms is not None and i >= maxterms:
            out.append(f"... ({len(poly)} terms)")
            break
        c = fq(co)
        mons = "*".join(
            (f"{x}**{e}" if e > 1 else x) for x, e in zip(names, mon) if e
        )
        if mons:
            if c == 1:
                out.append(mons)
            elif c == -1:
                out.append("-" + mons)
            else:
                out.append(f"{c}*{mons}")
        else:
            out.append(str(c))
    if not out:
        return "0"
    return " + ".join(out).replace("+ -", "- ")


def rational_content_normalize(E: fmpq_mpoly, ctx) -> fmpq_mpoly:
    """Primitive integer coefficients, positive leading coefficient."""
    if E.is_zero():
        return E
    coeffs = E.coeffs()
    L = 1
    for co in coeffs:
        L = math.lcm(L, int(fmpq(co).q))
    g = 0
    for co in coeffs:
        g = math.gcd(g, int(fmpq(co).p) * (L // int(fmpq(co).q)))
    lead = fq(coeffs[0])
    sgn = 1 if lead > 0 else -1
    scale = fmpq(sgn * L, g)
    if scale == 1:
        return E
    return E * ctx.constant(scale)


class Cascade:
    def __init__(self, R: LaurentRing, eqs, units, sets=None, max_norm_terms=200000):
        self.R = R
        self.ctx = R.ctx
        self.names = R.names
        self.units = list(units)
        for u in self.units:
            if u not in self.names:
                raise SystemExit(f"unit {u!r} is not an unknown of the system")
        self.unit_idx = {self.names.index(u) for u in self.units}
        self.max_norm_terms = max_norm_terms
        self.cur = {}
        self.order = []
        for e in eqs:
            key = (e.row, e.key)
            self.cur[key] = e.poly
            self.order.append(key)
        self.order.sort(key=self._sortkey)
        self.eliminated = []
        self.steps = []
        self.status = None
        self.final = None
        self.sets = dict(sets or {})
        for name, val in self.sets.items():
            self._apply_constant(name, val)

    # -- ordering ------------------------------------------------------------
    @staticmethod
    def _sortkey(key):
        row, k = key
        if k == "res":
            return (-(10**9), row)
        return (k, row)

    def power_of(self, key):
        return key[1]

    # -- structure tests -----------------------------------------------------
    def monomial_parts(self, E):
        """For a one-term E: (coeff, unit-exponents, non-unit (idx, exp) list)."""
        mon = E.monoms()[0]
        co = E.coeffs()[0]
        units = {i: e for i, e in enumerate(mon) if e and i in self.unit_idx}
        nonunit = [(i, e) for i, e in enumerate(mon) if e and i not in self.unit_idx]
        return co, units, nonunit

    def is_unit_monomial(self, A) -> bool:
        if len(A) != 1:
            return False
        _, _, nonunit = self.monomial_parts(A)
        return not nonunit

    def linear_split(self, E, i):
        """E = A * x_i + B with x_i absent from B (degree of x_i must be 1)."""
        x = self.ctx.gens()[i]
        B = E.subs({self.names[i]: fmpq(0)})
        A = (E - B) / x
        return A, B

    # -- substitutions -------------------------------------------------------
    def _normalize(self, E):
        if E.is_zero():
            return E
        tc = E.term_content()
        mon = tc.monoms()[0]
        umon = {}
        for i in self.unit_idx:
            if mon[i]:
                umon[i] = mon[i]
        if umon and len(E) > 1:
            gens = self.ctx.gens()
            div = self.ctx.constant(fmpq(1))
            for i, e in umon.items():
                div = div * gens[i] ** e
            E = E / div
        if len(E) <= self.max_norm_terms:
            E = rational_content_normalize(E, self.ctx)
        return E

    def _apply_constant(self, name, val):
        for key in list(self.cur):
            E = self.cur[key]
            if E.degrees()[self.names.index(name)] > 0:
                self.cur[key] = self._normalize(E.subs({name: fmpq(val.numerator, val.denominator)}))

    def _apply_zero(self, i):
        name = self.names[i]
        for key in list(self.cur):
            E = self.cur[key]
            if E.is_zero():
                continue
            if E.degrees()[i] > 0:
                self.cur[key] = self._normalize(E.subs({name: fmpq(0)}))

    def _apply_linear(self, i, A, B):
        """x_i = -B/A in every equation, kept polynomial by the unit factor A^d."""
        name = self.names[i]
        x = self.ctx.gens()[i]
        negB = -B
        for key in list(self.cur):
            E = self.cur[key]
            if E.is_zero():
                continue
            d = E.degrees()[i]
            if d == 0:
                continue
            # coefficients P_e of x^e, C-level extraction
            P = []
            q = E
            for e in range(d + 1):
                c = q.subs({name: fmpq(0)})
                P.append(c)
                if e < d:
                    q = (q - c) / x
            acc = self.ctx.constant(fmpq(0))
            for e, Pe in enumerate(P):
                if Pe.is_zero():
                    continue
                acc = acc + Pe * negB**e * A ** (d - e)
            self.cur[key] = self._normalize(acc)

    # -- main loop -----------------------------------------------------------
    def live(self):
        return [k for k in self.order if not self.cur[k].is_zero()]

    def find_contradiction(self):
        for key in self.live():
            E = self.cur[key]
            if len(E) == 1:
                _, _, nonunit = self.monomial_parts(E)
                if not nonunit:
                    return key
        return None

    def find_pivot(self, keys):
        """Radical pivots first (smallest exponent, then variable order), then
        linear pivots (smallest B, then variable order)."""
        rad = []
        for key in keys:
            E = self.cur[key]
            if len(E) == 1:
                co, units, nonunit = self.monomial_parts(E)
                if len(nonunit) == 1:
                    i, e = nonunit[0]
                    rad.append((e, i, key))
        if rad:
            e, i, key = min(rad)
            return ("radical", key, i, e, None, None)
        lin = []
        for key in keys:
            E = self.cur[key]
            degs = E.degrees()
            for i in range(1, len(self.names)):
                if degs[i] == 1 and i not in self.unit_idx:
                    A, B = self.linear_split(E, i)
                    if self.is_unit_monomial(A):
                        lin.append((len(B), i, key, A, B))
        if lin:
            lin.sort(key=lambda t: (t[0], t[1], self._sortkey(t[2])))
            nb, i, key, A, B = lin[0]
            return ("linear", key, i, 1, A, B)
        return None

    def nonunit_support(self, E):
        degs = E.degrees()
        return tuple(i for i in range(1, len(self.names)) if degs[i] and i not in self.unit_idx)

    def find_resultant_pivot(self, live):
        """Pairs of live equations with the same two non-unit unknowns {x, y};
        first pair (in pole order) whose resultant in y is c*U*x^e (or in x is
        c*U*y^e).  Returns (key1, key2, i_x, i_y, e, R) or None."""
        groups = {}
        for key in live:
            E = self.cur[key]
            sup = self.nonunit_support(E)
            if len(sup) == 2:
                groups.setdefault(sup, []).append(key)
        for sup in sorted(groups, key=lambda t: self._sortkey(groups[t][0])):
            keys = groups[sup]
            for a in range(len(keys)):
                for b in range(a + 1, len(keys)):
                    E1, E2 = self.cur[keys[a]], self.cur[keys[b]]
                    for ix, iy in ((sup[0], sup[1]), (sup[1], sup[0])):
                        R = E1.resultant(E2, self.names[iy])
                        if R.is_zero() or len(R) != 1:
                            continue
                        co, units, nonunit = self.monomial_parts(R)
                        if len(nonunit) == 1 and nonunit[0][0] == ix:
                            return (keys[a], keys[b], ix, iy, int(nonunit[0][1]), R)
        return None

    def run(self, max_steps=10000, log=print, strict_lowest=False, allow_resultant=False):
        """strict_lowest: pivots only at the most negative live power (the
        letter of the specification); default: scan upward in pole order when
        the lowest power has no pivot (every step is still one deduction from
        one equation; the transcript records the power and the lowest live
        power at that moment)."""
        t0 = time.time()
        step = 0
        self.strict_lowest = strict_lowest
        while True:
            live = self.live()
            if not live:
                self.status = "exhausted-consistent"
                log("  every equation reduced to 0: the remaining unknowns are free; "
                    "the system is NOT empty (with the eliminated unknowns as substituted)")
                break
            ck = self.find_contradiction()
            if ck is not None:
                E = self.cur[ck]
                self.status = "empty"
                self.final = {
                    "eq": list(ck),
                    "vpow": ck[1],
                    "short": poly_str(E, self.names),
                }
                log(f"  CONTRADICTION at v^{ck[1]} row {ck[0]}: {poly_str(E, self.names)} = 0 "
                    f"with units {self.units} nonzero: the system is empty")
                break
            if step >= max_steps:
                self.status = "max-steps"
                break
            p = self.power_of(live[0])
            at_p = [k for k in live if self.power_of(k) == p]
            piv = self.find_pivot(at_p)
            scanned = False
            if piv is None and not strict_lowest:
                powers = sorted({self.power_of(k) for k in live}, key=lambda q: -(10**9) if q == "res" else q)
                for q in powers[1:]:
                    at_q = [k for k in live if self.power_of(k) == q]
                    piv = self.find_pivot(at_q)
                    if piv is not None:
                        scanned = True
                        break
            if piv is None and allow_resultant:
                rp = self.find_resultant_pivot(live)
                if rp is not None:
                    key1, key2, ix, iy, e, Rr = rp
                    step += 1
                    E1, E2 = self.cur[key1], self.cur[key2]
                    name = self.names[ix]
                    rec = {
                        "step": step, "vpow": key1[1], "lowest_live_vpow": p, "scanned": True,
                        "eq": list(key1), "eq2": list(key2), "type": "resultant",
                        "unknown": name, "eliminated_var": self.names[iy], "exponent": e,
                        "eq_terms": len(E1), "eq2_terms": len(E2),
                        "eq_short": poly_str(E1, self.names, maxterms=8),
                        "eq2_short": poly_str(E2, self.names, maxterms=8),
                        "resultant": poly_str(Rr, self.names),
                        "value": "0",
                    }
                    log(f"  step {step:3d}  v^{key1[1]:<5} row {key1[0]} & v^{key2[1]} row {key2[0]}  resultant in {self.names[iy]}: "
                        f"Res = {poly_str(Rr, self.names)}  =>  {name} = 0")
                    log(f"           E1 = {poly_str(E1, self.names, maxterms=8)}")
                    log(f"           E2 = {poly_str(E2, self.names, maxterms=8)}")
                    self._apply_zero(ix)
                    self.eliminated.append((name, "0"))
                    self.steps.append(rec)
                    continue
            if piv is None:
                self.status = "stalled"
                self.final = {"vpow": p, "eqs_at_power": [list(k) for k in at_p],
                              "scanned_all_powers": not strict_lowest,
                              "resultant_tried": allow_resultant}
                log(f"  no pivot at v^{p}" + ("" if strict_lowest else " nor at any higher power") +
                    f": {len(at_p)} equation(s) at v^{p}, {len(live)} live in total; stop")
                break
            kind, key, i, e, A, B = piv
            step += 1
            E = self.cur[key]
            name = self.names[i]
            rec = {
                "step": step,
                "vpow": key[1],
                "lowest_live_vpow": p,
                "scanned": scanned,
                "eq": list(key),
                "type": kind,
                "unknown": name,
                "eq_terms": len(E),
                "eq_short": poly_str(E, self.names, maxterms=6),
                "eq_sha256": hashlib.sha256(poly_str(E, self.names).encode()).hexdigest(),
            }
            if kind == "radical":
                co, units, nonunit = self.monomial_parts(E)
                rec["exponent"] = int(e)
                rec["unit_monomial"] = poly_str(
                    self.ctx.from_dict({tuple(units.get(j, 0) for j in range(len(self.names))): fmpq(1)}),
                    self.names,
                )
                rec["coefficient"] = str(fq(co))
                log(f"  step {step:3d}  v^{key[1]:<5} row {key[0]}  radical{'*' if scanned else ' '} "
                    f"{poly_str(E, self.names)} = 0  =>  {name} = 0")
                self._apply_zero(i)
                self.eliminated.append((name, "0"))
                rec["value"] = "0"
            else:
                rec["exponent"] = 1
                rec["coefficient"] = poly_str(A, self.names)
                rec["rest"] = poly_str(B, self.names)
                rec["rest_terms"] = len(B)
                rec["value"] = f"-({poly_str(B, self.names)})/({poly_str(A, self.names)})"
                log(f"  step {step:3d}  v^{key[1]:<5} row {key[0]}  linear{'*' if scanned else ' '}  "
                    f"{poly_str(E, self.names, maxterms=6)} = 0  =>  {name} = {rec['value'] if len(B) <= 6 else '-(' + poly_str(B, self.names, maxterms=4) + ')/(' + poly_str(A, self.names) + ')'}")
                self._apply_linear(i, A, B)
                self.eliminated.append((name, rec["value"]))
            self.steps.append(rec)
        self.time = time.time() - t0
        return self.status

    def residual(self):
        live = self.live()
        return [(k, self.cur[k]) for k in live]

    def remaining_unknowns(self):
        elim = {n for n, _ in self.eliminated} | set(self.sets)
        used = set()
        for k in self.live():
            degs = self.cur[k].degrees()
            for i in range(1, len(self.names)):
                if degs[i]:
                    used.add(self.names[i])
        return [n for n in self.names[1:] if n not in elim], sorted(used, key=self.names.index)


# --------------------------------------------------------------------------
# legacy comparison (exact set equality of normalized polynomials)
# --------------------------------------------------------------------------
def normalized_frozenset(terms):
    d = {tuple(m): fq(c) for m, c in terms}
    if not d:
        return frozenset()
    L = 1
    for c in d.values():
        L = math.lcm(L, c.denominator)
    g = 0
    for c in d.values():
        g = math.gcd(g, (c * L).numerator)
    lead = max(d)
    sgn = 1 if d[lead] > 0 else -1
    return frozenset((k, Fraction(c * L * sgn, g)) for k, c in d.items())


def canonical_hash(terms):
    """SHA256 of the normalized polynomial (primitive integer coefficients,
    positive coefficient at the lexicographically largest exponent tuple, v
    exponent dropped, terms sorted by exponent tuple).  The same function is
    duplicated in check_cascade.py so both sides hash independently."""
    d = {tuple(m)[1:]: fq(c) for m, c in terms}
    L = 1
    for c in d.values():
        L = math.lcm(L, c.denominator)
    g = 0
    for c in d.values():
        g = math.gcd(g, (c * L).numerator)
    lead = max(d)
    sgn = 1 if d[lead] > 0 else -1
    txt = ";".join(f"{','.join(map(str, k))}:{(c * L * sgn) // g}" for k, c in sorted(d.items()))
    return hashlib.sha256(txt.encode()).hexdigest()


def compare_legacy(pb, eqs, log=print):
    """Run collapsed_endgame_m3.py (unmodified source, output redirected to a
    temporary directory) and compare the two equation sets exactly."""
    src = LEGACY.read_text()
    tmp = tempfile.mkdtemp(prefix="legacy_")
    src2 = src.replace("OUT=Path.home()/'data'/'jc2-scratch'/'m3'", f"OUT=Path('{tmp}')")
    assert src2 != src, "legacy OUT line not found"
    ns = {}
    argv = sys.argv
    sys.argv = ["collapsed_endgame_m3.py", str(pb.n)]
    t = time.time()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src2, str(LEGACY), "exec"), ns)
    finally:
        sys.argv = argv
    tl = time.time() - t
    if ns["names"] != pb.R.names:
        log(f"  legacy names {ns['names']} != builder names {pb.R.names}")
        return False
    leg = set()
    for e in ns["eqs"]:
        leg.add(normalized_frozenset(
            (m, Fraction(int(c.numerator), int(c.denominator))) for m, c in e.terms()))
    mine = {normalized_frozenset(e.poly.terms()) for e in eqs}
    ok = mine == leg
    log(f"  legacy comparison n={pb.n}: legacy {len(ns['eqs'])} eqs ({tl:.1f}s) vs builder "
        f"{len(eqs)} eqs; distinct normalized polynomials {len(leg)} vs {len(mine)}; "
        f"symmetric difference {len(mine ^ leg)}; SAME SET: {ok}")
    return ok


# --------------------------------------------------------------------------
# msolve probe
# --------------------------------------------------------------------------
def msolve_probe(path: Path, timeout=60, log=print):
    out = path.with_suffix(".out")
    cmd = ["msolve", "-f", str(path), "-o", str(out), "-g", "2"]
    t = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        log(f"  msolve probe: timeout after {timeout}s (PROBE ONLY, not a proof)")
        return "timeout"
    dt = time.time() - t
    txt = out.read_text() if out.exists() else ""
    lines = [ln.strip() for ln in txt.strip().splitlines()]
    body = [ln for ln in lines if ln and not ln.startswith("#")]
    if txt.strip().startswith("[-1]") or body == ["[1]:"] or body == ["[1]:", "1"] or (
            len(body) >= 1 and body[0].rstrip(":,") == "[1]" and all(b in ("1", "1,") for b in body[1:])):
        verdict = "reduced basis {1}: empty mod 32003"
    elif r.returncode != 0:
        verdict = f"msolve exit {r.returncode}, no verdict"
    else:
        nb = [ln for ln in lines if ln.startswith("#length of basis")]
        verdict = f"nontrivial basis mod 32003 ({nb[0] if nb else len(body)} lines)"
    log(f"  msolve probe ({dt:.1f}s, exit {r.returncode}): {verdict}. "
        "A probe mod p is NOT a proof over Q and is not used as one.")
    return verdict


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def parse_bounds(s):
    """'0:-18..0,1:-12..0' -> {0: (-18, 0), 1: (-12, 0)}"""
    out = {}
    for part in s.split(","):
        j, rng = part.split(":")
        lo, hi = rng.split("..")
        out[int(j)] = (int(lo), int(hi))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", choices=["m3-collapsed"], help="the m=3 collapsed family of s-coordinate-reduction.md section 6")
    ap.add_argument("--m", type=int, help="generic mode: m")
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--pole-bounds", help="generic mode: 'j:lo..hi,...' v-exponent ranges of D_j, j=0..m-2")
    ap.add_argument("--t0-bounds", help="generic mode: 'lo..hi' v-exponent range of T_0 (default T_0 = 0)")
    ap.add_argument("--units", default="kappa", help="comma list of unknowns assumed nonzero (default kappa)")
    ap.add_argument("--set", action="append", default=[], help="name=rational, substituted before the cascade (e.g. kappa=0)")
    ap.add_argument("--compare-legacy", action="store_true", help="m3-collapsed: exact set comparison with collapsed_endgame_m3.py")
    ap.add_argument("--print-tails", action="store_true", help="print the tails at their leading pole orders")
    ap.add_argument("--no-cascade", action="store_true")
    ap.add_argument("--no-probe", action="store_true", help="never run msolve")
    ap.add_argument("--max-steps", type=int, default=10000)
    ap.add_argument("--strict-lowest", action="store_true", help="pivots only at the most negative live power (no upward scan)")
    ap.add_argument("--resultant", action="store_true", help="also allow the two-equation resultant pivot (d) when (a)/(b) fail")
    ap.add_argument("--transcript", help="JSON transcript path (default transcripts/<label>.json next to this script)")
    ap.add_argument("--data-dir", default=str(DEFAULT_DATA), help="where msolve inputs go")
    ap.add_argument("--write-msolve", action="store_true", help="also write the full system as msolve input")
    args = ap.parse_args(argv)

    t0 = time.time()
    if args.preset == "m3-collapsed":
        pb = preset_m3_collapsed(args.n)
        sysdef = {"preset": "m3-collapsed", "m": 3, "n": args.n}
        label = f"m3-collapsed_n{args.n}"
    elif args.m:
        if not args.pole_bounds:
            raise SystemExit("--pole-bounds required in generic mode")
        pbnd = parse_bounds(args.pole_bounds)
        for j in range(args.m - 1):
            if j not in pbnd:
                raise SystemExit(f"--pole-bounds lacks j={j}")
        t0b = None
        if args.t0_bounds:
            lo, hi = args.t0_bounds.split("..")
            t0b = (int(lo), int(hi))
        pb = generic_problem(args.m, args.n, pbnd, t0b)
        sysdef = {"generic": True, "m": args.m, "n": args.n,
                  "pole_bounds": {str(j): list(b) for j, b in pbnd.items()},
                  "t0_bounds": list(t0b) if t0b else None}
        label = f"generic_m{args.m}_n{args.n}"
    else:
        raise SystemExit("give --preset m3-collapsed or --m with --pole-bounds")
    sets = {}
    for s in args.set:
        k, v = s.split("=")
        sets[k.strip()] = Fraction(v.strip())
    if sets:
        label += "_" + "_".join(f"{k}{v}".replace("/", "over") for k, v in sets.items())
    units = [u.strip() for u in args.units.split(",") if u.strip()]
    units = [u for u in units if u not in sets]
    if args.strict_lowest:
        label += "_strict"
    if args.resultant:
        label += "_res"

    print(f"== {pb.label}: {len(pb.R.unknowns)} unknowns: {', '.join(pb.R.unknowns)}")
    print(f"   modes c_k for k in {pb.modes} (c_{pb.n} = 1); units {units}; presets {sets or '-'}")
    eqs, info = build_residual_system(pb)
    t_build = time.time() - t0
    nterms = sum(len(e.poly) for e in eqs)
    print(f"   build {t_build:.2f}s: {len(eqs)} coefficient equations, {nterms} terms; "
          f"tail v-ranges {info['tail_support']}")
    if args.print_tails or args.m:
        for l, tl in info["tails"].items():
            rng = tl.v_range()
            print(f"   t_{l}: v-range {rng}")
            if rng:
                cs = tl.v_coeffs()
                for j in sorted(cs)[:3]:
                    print(f"      [v^{j}] t_{l} = {poly_str(cs[j], pb.R.names, maxterms=8)}")
        rows = {}
        for e in eqs:
            rows.setdefault(e.row, []).append(e)
        for l in sorted(rows):
            es = sorted(rows[l], key=lambda e: (e.key if e.key != "res" else -10**9))
            e0 = es[0]
            print(f"   row {l}: {len(es)} equations, leading v^{e0.key}: {poly_str(e0.poly, pb.R.names, maxterms=8)}")

    ok_legacy = None
    if args.compare_legacy:
        if args.preset != "m3-collapsed":
            raise SystemExit("--compare-legacy needs --preset m3-collapsed")
        ok_legacy = compare_legacy(pb, eqs)

    data_dir = Path(args.data_dir)
    if args.write_msolve:
        data_dir.mkdir(parents=True, exist_ok=True)
        for ch, tag in ((0, "Q"), (32003, "fp")):
            path = data_dir / f"{label}_{tag}.ms"
            path.write_text(msolve_text([e.poly for e in eqs], pb.R.names, ch, saturate=("eta", "kappa")))
            print(f"   wrote {path} ({path.stat().st_size/1e6:.2f} MB)")

    transcript = {
        "tool": "cascade.py",
        "system": {**sysdef, "unknowns": pb.R.unknowns, "modes": pb.modes,
                   "units": units, "sets": {k: str(v) for k, v in sets.items()}},
        "equations": {"count": len(eqs), "ids": [e.id for e in eqs], "terms": nterms,
                      "hashes": {f"{e.row},{e.key}": canonical_hash(e.poly.terms()) for e in eqs}},
        "timing": {"build_s": round(t_build, 3)},
        "legacy_same_set": ok_legacy,
    }
    if args.no_cascade:
        print("   (no cascade requested)")
        return 0

    print(f"== cascade (units {units}; {'strict lowest power' if args.strict_lowest else 'scan upward when the lowest power has no pivot; * marks a scanned step'})")
    cas = Cascade(pb.R, eqs, units, sets=sets)
    status = cas.run(max_steps=args.max_steps, strict_lowest=args.strict_lowest, allow_resultant=args.resultant)
    transcript["system"]["strict_lowest"] = args.strict_lowest
    transcript["system"]["resultant_pivots"] = args.resultant
    print(f"   status: {status}; {len(cas.steps)} steps; cascade time {cas.time:.2f}s")
    rem_unknowns, used = cas.remaining_unknowns()
    transcript["steps"] = cas.steps
    transcript["result"] = {"status": status, "final": cas.final,
                            "eliminated": [n for n, _ in cas.eliminated],
                            "remaining_unknowns": rem_unknowns}
    transcript["timing"]["cascade_s"] = round(cas.time, 3)
    if status == "empty":
        print("   The transcript, once re-verified by check_cascade.py, is an exact emptiness proof "
              f"for this fixed (m,n) = ({pb.m},{pb.n}) with {units} nonzero, and nothing more.")
    else:
        res = cas.residual()
        print(f"   residual: {len(res)} equations; unknowns not eliminated: {rem_unknowns}; "
              f"unknowns occurring: {used}")
        if cas.final and "vpow" in cas.final:
            p = cas.final["vpow"]
            print(f"   equations at the stalled power v^{p}:")
            for k, E in res:
                if k[1] == p:
                    print(f"      row {k[0]}: {poly_str(E, pb.R.names, maxterms=10)}")
        transcript["result"]["residual_count"] = len(res)
        transcript["result"]["residual_short"] = [
            {"eq": list(k), "terms": len(E), "short": poly_str(E, pb.R.names, maxterms=10)} for k, E in res[:40]]
        if status in ("stalled", "max-steps") and res:
            data_dir.mkdir(parents=True, exist_ok=True)
            path = data_dir / f"{label}_residual_fp.ms"
            polys = [E for _, E in res]
            path.write_text(msolve_text(polys, pb.R.names, 32003,
                                        saturate=("eta", "kappa") if "kappa" in units else None))
            size = path.stat().st_size
            print(f"   residual msolve input {path} ({size/1e6:.2f} MB)")
            transcript["result"]["residual_msolve"] = str(path)
            if not args.no_probe and size < 1_000_000:
                transcript["result"]["msolve_probe"] = msolve_probe(path, timeout=60)
            elif not args.no_probe:
                print("   residual over 1 MB: no msolve probe")
    tpath = Path(args.transcript) if args.transcript else HERE / "transcripts" / f"{label}.json"
    tpath.parent.mkdir(parents=True, exist_ok=True)
    tpath.write_text(json.dumps(transcript, indent=1))
    print(f"   transcript {tpath} ({tpath.stat().st_size/1e3:.1f} kB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
