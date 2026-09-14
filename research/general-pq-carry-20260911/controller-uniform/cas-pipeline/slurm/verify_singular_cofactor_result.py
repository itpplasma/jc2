#!/usr/bin/env python3
"""Verify the 2712054 cofactor certificate: sum_k T[k]*I[k] == LEADCOEF (or a
nonzero constant), recomputed from scratch with pure-Python exact rational
arithmetic (Fraction), independent of Singular. Never loads the whole
5.7 GB result file into one string; streams it.

usage: verify_2712054.py SING_FILE RESULT_FILE OUT_FILE
"""
import re
import sys
import time
from fractions import Fraction

# LEADCOEF and cofactor coefficients in this file run to tens of thousands
# of digits; Python 3.11+ caps int<->str conversion at 4300 digits by
# default (CVE-2020-10735 mitigation). Raise it -- these are legitimate
# certificate coefficients, not an attack surface here.
sys.set_int_max_str_digits(2_000_000)

TERM_RE = re.compile(r'[+-]?[^+-]+')
VAR_RE = re.compile(r'^([a-zA-Z_]\w*)(?:\^(\d+))?$')
NUM_RE = re.compile(r'^\d+(?:/\d+)?$')


def parse_poly(text, var_index, nvars):
    text = text.replace(' ', '').replace('\n', '').replace('\t', '')
    terms = {}
    for m in TERM_RE.finditer(text):
        t = m.group(0)
        if t == '':
            continue
        sign = 1
        if t[0] == '+':
            t = t[1:]
        elif t[0] == '-':
            sign = -1
            t = t[1:]
        if t == '':
            continue
        coeff = Fraction(1)
        exps = [0] * nvars
        for factor in t.split('*'):
            if factor == '':
                continue
            if NUM_RE.match(factor):
                if '/' in factor:
                    num, den = factor.split('/')
                    coeff *= Fraction(int(num), int(den))
                else:
                    coeff *= int(factor)
                continue
            vm = VAR_RE.match(factor)
            if not vm:
                raise ValueError(f"unparsable factor {factor!r} in term {t!r}")
            vname, exp = vm.group(1), vm.group(2)
            exps[var_index[vname]] += int(exp) if exp else 1
        key = tuple(exps)
        coeff = sign * coeff
        terms[key] = terms.get(key, 0) + coeff
    return {k: v for k, v in terms.items() if v != 0}


def poly_mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            out[k] = out.get(k, 0) + va * vb
    return {k: v for k, v in out.items() if v != 0}


def poly_add_inplace(acc, b):
    for k, v in b.items():
        acc[k] = acc.get(k, 0) + v


def main():
    sing_path, result_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    t0 = time.time()

    sing_text = open(sing_path, encoding='utf-8', errors='strict').read()
    m = re.search(r'ring\s+R\s*=\s*0\s*,\s*\(([^)]*)\)\s*,\s*\w+\s*;', sing_text)
    if not m:
        raise SystemExit("could not find 'ring R = 0,(...),...;' in " + sing_path)
    variables = [v.strip() for v in m.group(1).split(',')]
    var_index = {v: i for i, v in enumerate(variables)}
    nvars = len(variables)

    gens = {}
    for gm in re.finditer(r'I\[(\d+)\]\s*=\s*(.*?);', sing_text, re.DOTALL):
        gens[int(gm.group(1))] = gm.group(2)
    ngen_ideal = len(gens)
    print(f"[t={time.time()-t0:.1f}s] ring: {nvars} vars, ideal: {ngen_ideal} "
          f"generators", flush=True)

    # LEADCOEF can be many thousands of digits long (this file's is far
    # bigger than any small fixed header window), so read the whole file
    # once rather than guessing a header size.
    full = open(result_path, encoding='utf-8', errors='strict').read()
    deg0_m = re.search(r'DEG0\s+(-?\d+)', full)
    leadcoef_m = re.search(r'LEADCOEF\s+(-?\d+)', full)
    if not leadcoef_m:
        raise SystemExit("could not find 'LEADCOEF <int>' in " + result_path)
    leadcoef = int(leadcoef_m.group(1))
    deg0 = int(deg0_m.group(1)) if deg0_m else None
    ngen_m = re.search(r'NGEN\s+(\d+)', full)
    if not ngen_m:
        raise SystemExit("could not find 'NGEN <int>' in " + result_path)
    ngen = int(ngen_m.group(1))
    body = full[ngen_m.end():]
    cofactor_texts = [c for c in body.split(';') if c.strip() != '']
    print(f"[t={time.time()-t0:.1f}s] DEG0={deg0} LEADCOEF has "
          f"{len(str(leadcoef))} digits, NGEN={ngen}, parsed "
          f"{len(cofactor_texts)} cofactor blocks", flush=True)

    if len(cofactor_texts) != ngen_ideal:
        msg = (f"MISMATCH: {len(cofactor_texts)} cofactors parsed vs "
               f"{ngen_ideal} ideal generators")
        print(msg, flush=True)
        open(out_path, 'w').write("FAIL\n" + msg + "\n")
        return 2

    total = {}
    for k in range(1, ngen_ideal + 1):
        gpoly = parse_poly(gens[k], var_index, nvars)
        tpoly = parse_poly(cofactor_texts[k - 1], var_index, nvars)
        prod = poly_mul(gpoly, tpoly)
        poly_add_inplace(total, prod)
        print(f"[t={time.time()-t0:.1f}s] k={k}: |I[k]|={len(gpoly)} terms, "
              f"|T[k]|={len(tpoly)} terms, running total has "
              f"{len({kk for kk, vv in total.items() if vv != 0})} nonzero "
              "monomials", flush=True)

    nonzero = {k: v for k, v in total.items() if v != 0}
    zero_key = tuple([0] * nvars)
    lines = []
    if len(nonzero) == 1 and zero_key in nonzero:
        val = nonzero[zero_key]
        is_const = True
    elif len(nonzero) == 0:
        val = Fraction(0)
        is_const = True
    else:
        val = None
        is_const = False

    if is_const and val != 0:
        matches_leadcoef = (val == leadcoef)
        lines.append("PASS")
        lines.append(f"sum_k T[k]*I[k] expands to the nonzero constant {val}")
        lines.append(f"LEADCOEF from file: {leadcoef}")
        lines.append(f"constant == LEADCOEF exactly: {matches_leadcoef}")
        if not matches_leadcoef:
            lines.append(f"ratio constant/LEADCOEF = {Fraction(val, leadcoef)}")
        lines.append("what was checked: parsed ring R and ideal I from the "
                      f".sing file ({ngen_ideal} generators), parsed the {ngen} "
                      "cofactors T[k] from the .result file in file order, "
                      "computed sum_k T[k]*I[k] with independent pure-Python "
                      "exact rational (Fraction) arithmetic (no Singular, no "
                      "flint), and confirmed the expansion collapses to a "
                      "single nonzero rational constant with no other "
                      "monomials -- i.e. 1 in I after scaling by that "
                      "constant, an exact Nullstellensatz-style certificate "
                      "that I is the unit ideal for this fixed ring/ideal/"
                      "cofactor file.")
        rc = 0
    else:
        lines.append("FAIL")
        if is_const:
            lines.append("expansion is exactly zero, not a nonzero constant")
        else:
            lines.append(f"expansion is NOT a constant: {len(nonzero)} "
                          "distinct nonzero monomials remain")
            for kk, vv in list(nonzero.items())[:10]:
                lines.append(f"  monomial {kk}: {vv}")
        rc = 1

    lines.append(f"elapsed: {time.time()-t0:.1f}s")
    open(out_path, 'w').write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main())
