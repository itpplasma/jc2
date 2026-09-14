#!/usr/bin/env python3
"""T9 helper library for t9-route-b-sector-cas-20260914.md.

Corrected normalized GGV system (r3-resj-uniform-astra-20260914.md, (1)):
  q monic of degree d, q(0)=m, q'(0)=0; A of degree 2d, A(0)=-m^2/4,
  A'(0)=b, [y^2]A=c; mu1=-mc/3, mu0=bc/3, B=mq/4-by/6,
  E = 6(A-q^2/4+B)^2 - 4yAA' - 6B^2 + byq^2 - 3mu1 y^2 q + 6mu0 y^3 = 0.
Everything here is built from that definition; the notes' derived formulas
(contact principal part, origin expansion) are re-derived in the checker
from E before they are used by the profile systems.

Fixed-d systems are written in msolve grammar and decided by msolve
(char 0 when it finishes, else a large prime as evidence only).
"""
import hashlib
import math
import os
import re
import subprocess
import time
from itertools import combinations

import sympy as S
from sympy import Rational as Rat

y = S.Symbol('y')
m_, b_, c_, a_ = S.symbols('m b c a')

HERE = os.path.dirname(os.path.abspath(__file__))
TRANSCRIPTS = os.path.join(HERE, 'controller-uniform', 'cas-pipeline',
                           't9-route-b')


def E_full(A, q, mm, bb, cc):
    mu1 = -mm * cc / 3
    mu0 = bb * cc / 3
    B = mm * q / 4 - bb * y / 6
    return S.expand(6 * (A - q**2 / 4 + B)**2 - 4 * y * A * S.diff(A, y)
                    - 6 * B**2 + bb * y * q**2 - 3 * mu1 * y**2 * q
                    + 6 * mu0 * y**3)


def f_d(d, a=a_):
    return (6 - 8 * d) * a**2 - 3 * a + Rat(3, 8)


def theta_of(a=a_):
    return Rat(1, 2) - 1 / (8 * a)


def generic_qA(d, m=m_, b=b_, c=c_, a=a_):
    """q with free c_2..c_{d-1}, A with free a_3..a_{2d-1}; returns
    (q, A, cvars, avars)."""
    cs = list(S.symbols('c2:%d' % d)) if d > 2 else []
    As = list(S.symbols('a3:%d' % (2 * d)))
    q = y**d + sum(cs[i - 2] * y**i for i in range(2, d)) + m
    A = (a * y**(2 * d) + sum(As[i - 3] * y**i for i in range(3, 2 * d))
         + c * y**2 + b * y - m**2 / 4)
    return q, A, cs, As


def rows(E, d):
    P = S.Poly(E, y)
    return [S.expand(P.coeff_monomial(y**i)) for i in range(4 * d + 1)]


# ---------------------------------------------------------------- msolve I/O

def as_int_terms(expr, syms):
    poly = S.Poly(S.expand(expr), *syms)
    terms = [(mon, Rat(co)) for mon, co in poly.terms() if co]
    if not terms:
        return []
    lcm = 1
    for _, co in terms:
        lcm = math.lcm(lcm, int(co.q))
    ints = [(mon, int(co * lcm)) for mon, co in terms]
    g = 0
    for _, co in ints:
        g = math.gcd(g, abs(co))
    if g > 1:
        ints = [(mon, co // g) for mon, co in ints]
    return ints


def term_string(mon, coeff, names):
    factors = []
    for name, e in zip(names, mon):
        if e == 1:
            factors.append(name)
        elif e > 1:
            factors.append(f"{name}^{e}")
    if not factors:
        return str(coeff)
    if coeff == 1:
        return "*".join(factors)
    if coeff == -1:
        return "-" + "*".join(factors)
    return str(coeff) + "*" + "*".join(factors)


def poly_string(ints, names):
    if not ints:
        return "0"
    out = []
    for mon, coeff in sorted(ints, key=lambda t: t[0], reverse=True):
        s = term_string(mon, coeff, names)
        out.append(s if (not out or s.startswith("-")) else "+" + s)
    return "".join(out)


def write_ms(path, syms, polys, char):
    names = [str(s) for s in syms]
    lines = []
    for expr in polys:
        ints = as_int_terms(expr, syms)
        if ints:
            lines.append(poly_string(ints, names))
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w') as fh:
        fh.write(",".join(names) + "\n" + str(char) + "\n"
                 + ",\n".join(lines) + "\n")
    return len(lines)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        h.update(fh.read())
    return h.hexdigest()


def run_msolve(ms_path, out_path, threads=4, timeout=600, extra=()):
    """Run msolve; returns (verdict, seconds). verdict in
    EMPTY / FINITE / INFINITE / TIMEOUT / ERROR."""
    cmd = ['msolve', '-f', ms_path, '-o', out_path, '-t', str(threads)]
    cmd += list(extra)
    t0 = time.monotonic()
    try:
        subprocess.run(cmd, check=False, timeout=timeout,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return 'TIMEOUT', time.monotonic() - t0
    dt = time.monotonic() - t0
    if not os.path.exists(out_path):
        return 'ERROR', dt
    txt = open(out_path).read().strip()
    mm = re.match(r"\[\s*(-?\d+)", txt)
    if not mm:
        return 'ERROR', dt
    dim = int(mm.group(1))
    return {-1: 'EMPTY', 0: 'FINITE', 1: 'INFINITE'}.get(dim, 'ERROR'), dt


def decide(tag, syms, polys, char=0, threads=4, timeout=600, keep=True,
           fallback_prime=1073741827):
    """Write the system, run msolve in char 0; if it times out, rerun modulo
    fallback_prime (evidence only). Returns dict with verdicts/hashes."""
    os.makedirs(TRANSCRIPTS, exist_ok=True)
    rec = {'tag': tag, 'nvars': len(syms), 'ngens': None}
    base = os.path.join(TRANSCRIPTS, tag)
    ms0 = base + '.ms'
    rec['ngens'] = write_ms(ms0, syms, polys, char)
    rec['sha256_ms'] = sha256(ms0)
    v, dt = run_msolve(ms0, base + '.msout.txt', threads, timeout)
    rec['char0'] = (v, round(dt, 2))
    if v == 'TIMEOUT' and fallback_prime:
        msp = base + f'.p{fallback_prime}.ms'
        write_ms(msp, syms, polys, fallback_prime)
        rec['sha256_ms_p'] = sha256(msp)
        vp, dtp = run_msolve(msp, base + f'.p{fallback_prime}.msout.txt',
                             threads, timeout)
        rec['modp'] = (vp, round(dtp, 2), fallback_prime)
    if not keep:
        for f in (ms0, base + '.msout.txt'):
            if os.path.exists(f):
                os.remove(f)
    return rec


# ------------------------------------------------------- full fixed-d systems

def full_system(d, sector, m_stratum, with_fd=True):
    """The complete corrected normalized system at fixed d.

    sector 'c0': c=0, b=1 (weighted scaling y->lam y, weight(b)=2d-1).
    sector 'bc': b=1, c free with saturation c*w=1.
    m_stratum 'm0': m=0;  'mnz': m free with saturation (m*w=1, folded in w).
    Returns (syms, polys).  Both leading roots are covered by f_d(a)=0;
    over Q the two roots are Galois conjugate, so emptiness is root-independent.
    """
    w = S.Symbol('w')
    m = S.Integer(0) if m_stratum == 'm0' else m_
    c = S.Integer(0) if sector == 'c0' else c_
    q, A, cs, As = generic_qA(d, m=m, b=S.Integer(1), c=c)
    E = E_full(A, q, m, S.Integer(1), c)
    polys = [r for r in rows(E, d) if r != 0]
    if with_fd:
        polys.append(f_d(d))
    sat = S.Integer(1)
    syms = list(cs) + list(As) + [a_]
    if m_stratum == 'mnz':
        syms.append(m_)
        sat *= m_
    if sector == 'bc':
        syms.append(c_)
        sat *= c_
    if sat != 1:
        syms.append(w)
        polys.append(sat * w - 1)
    return syms, polys


# ------------------------------------------------------- profile enumeration

def partitions(n, maxpart=None):
    """Integer partitions of n as non-increasing tuples."""
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def typed_partitions(n):
    """Multisets of (multiplicity, type) with type in 's' (simple-A zero) or
    'r' (A nonzero), total multiplicity n; returned as sorted tuples."""
    out = set()
    for part in partitions(n):
        L = len(part)
        for mask in range(1 << L):
            typed = tuple(sorted(((part[i], 's' if (mask >> i) & 1 else 'r')
                                  for i in range(L)), reverse=True))
            out.add(typed)
    return sorted(out, reverse=True)


def profiles(d, m_stratum, require_contact=True):
    """All multiplicity profiles of q at c=0.

    m0: q = y^k H J, k>=2; mnz: k=0.  H: contact roots (ord_alpha A = 2e),
    J: noncontact roots, each 's' (A simple zero) or 'r' (A(beta) != 0).
    Fields: k, H (tuple of e), J (tuple of (f,type)), h, t, j, u, s, and the
    budget flags computed in budget_flags()."""
    out = []
    ks = range(2, d + 1) if m_stratum == 'm0' else [0]
    for k in ks:
        n = d - k
        for h in range(0, n + 1):
            for H in partitions(h):
                if require_contact and not H:
                    continue
                for J in typed_partitions(n - h):
                    pr = {'d': d, 'm': m_stratum, 'k': k, 'H': H, 'J': J,
                          'h': h, 't': len(H), 'j': n - h, 'u': len(J),
                          's': sum(1 for f, ty in J if ty == 's')}
                    pr.update(budget_flags(pr))
                    out.append(pr)
    return out


def budget_flags(pr):
    """Necessary divisor inequalities, re-derived in the note (section 2):
    m0:  (B1) h - t <= j      (F' divisibility, ord_alpha Delta = 4e-1)
         (B2) 2h + s >= 2k-1  (numerator of T divisible by y^(2k-2))
    mnz: (B3) 3h <= 2d        (H^3 | Delta, deg Delta = 2d, Delta(0) = -m^2)
         (B4) 2h + s >= 3     (numerator of T divisible by y^2)
    """
    k, h, t, j, s, d = pr['k'], pr['h'], pr['t'], pr['j'], pr['s'], pr['d']
    if pr['m'] == 'm0':
        return {'B1': h - t <= j, 'B2': 2 * h + s >= 2 * k - 1,
                'feasible': (h - t <= j) and (2 * h + s >= 2 * k - 1)}
    return {'B3': 3 * h <= 2 * d, 'B4': 2 * h + s >= 3,
            'feasible': (3 * h <= 2 * d) and (2 * h + s >= 3)}


def profile_tag(pr):
    H = 'H' + ''.join(str(e) for e in pr['H'])
    J = 'J' + ''.join(f'{f}{ty}' for f, ty in pr['J'])
    return f"d{pr['d']}_{pr['m']}_k{pr['k']}_{H}_{J}"


def profile_system(pr, with_fd=True):
    """Full system E=0 restricted to the profile, in root coordinates.
    b=1; m=0 or m free (saturated).  Contact alpha of multiplicity e:
    A^{(i)}(alpha)=0 for i<2e.  Simple-A beta: A(beta)=0, A'(beta)=-1/2.
    Regular beta: A(beta)*w_beta = 1.  All roots distinct and nonzero."""
    d, k = pr['d'], pr['k']
    m = S.Integer(0) if pr['m'] == 'm0' else m_
    q, A, cs, As = generic_qA(d, m=m, b=S.Integer(1), c=S.Integer(0))
    E = E_full(A, q, m, S.Integer(1), S.Integer(0))
    polys = [r for r in rows(E, d) if r != 0]
    if with_fd:
        polys.append(f_d(d))
    alphas = list(S.symbols('al1:%d' % (pr['t'] + 1))) if pr['t'] else []
    betas = list(S.symbols('be1:%d' % (pr['u'] + 1))) if pr['u'] else []
    qprof = y**k
    for al, e in zip(alphas, pr['H']):
        qprof *= (y - al)**e
    for be, (f, ty) in zip(betas, pr['J']):
        qprof *= (y - be)**f
    Pq = S.Poly(S.expand(qprof), y)
    for i in range(0, d):
        coef = Pq.coeff_monomial(y**i)
        if i == 0:
            polys.append(S.expand(coef - m))
        elif i == 1:
            polys.append(S.expand(coef))
        else:
            polys.append(S.expand(coef - cs[i - 2]))
    sats = []
    for al, e in zip(alphas, pr['H']):
        for i in range(2 * e):
            polys.append(S.expand(S.diff(A, y, i).subs(y, al)))
    for be, (f, ty) in zip(betas, pr['J']):
        if ty == 's':
            polys.append(S.expand(A.subs(y, be)))
            polys.append(S.expand(S.diff(A, y).subs(y, be) + Rat(1, 2)))
        else:
            sats.append(S.expand(A.subs(y, be)))
    roots = alphas + betas
    for r1, r2 in combinations(roots, 2):
        sats.append(r1 - r2)
    for r in roots:
        sats.append(r)
    if pr['m'] == 'mnz':
        sats.append(m_)
    ws = list(S.symbols('w1:%d' % (len(sats) + 1))) if sats else []
    for wi, s_ in zip(ws, sats):
        polys.append(S.expand(wi * s_ - 1))
    syms = list(cs) + list(As) + [a_] + roots + ws
    if pr['m'] == 'mnz':
        syms.append(m_)
    return syms, polys


# ------------------------------------------------- T-route (local) systems

def profile_roots(pr):
    """Root symbols and q = y^k prod (y-al)^e prod (y-be)^f (b=1)."""
    d, k = pr['d'], pr['k']
    alphas = list(S.symbols('al1:%d' % (pr['t'] + 1))) if pr['t'] else []
    betas = list(S.symbols('be1:%d' % (pr['u'] + 1))) if pr['u'] else []
    q = y**k
    for al, e in zip(alphas, pr['H']):
        q *= (y - al)**e
    for be, (f, ty) in zip(betas, pr['J']):
        q *= (y - be)**f
    return alphas, betas, S.expand(q)


def t_route_system(pr, stage='L', with_fd=True):
    """Necessary conditions of the T-route for one profile, root coordinates.

    T = N_T/(H_D J_s), H_D = prod (y-al)^(2e), J_s = prod_{simple-A} (y-be),
    deg N_T = 2h+s-1 (unknown coefficients n_i).
    Contact principal parts: T - Phi regular at every contact,
       Phi = (-2by + 3mq - 6yqq')/(3yq^2), b=1;
    simple-A residues: res_be T = 1;
    origin: m=0: N_T = O(y^(2k-2)) and
            [y^(2k-2)]T = -h0^2 k/(2b(4k-3)), h0 = (q/y^k)(0);
            m!=0: T = O(y^2);
    infinity: lc(N_T) = theta = 1/2 - 1/(8a).
    stage 'P' adds polynomiality of A = C H_D J_s/(4 D_A), D_A = H_D J_s - 2yN_T:
       rem(C H_D J_s, D_A) = 0, C = q^2 - 2mq + 4by.
    Saturation: roots distinct and nonzero, m != 0 in mnz."""
    d, k = pr['d'], pr['k']
    m = S.Integer(0) if pr['m'] == 'm0' else m_
    b = S.Integer(1)
    alphas, betas, q = profile_roots(pr)
    h, s = pr['h'], pr['s']
    nT = list(S.symbols('n0:%d' % (2 * h + s))) if 2 * h + s else []
    N_T = sum(n * y**i for i, n in enumerate(nT))
    H_D = S.Integer(1)
    for al, e in zip(alphas, pr['H']):
        H_D *= (y - al)**(2 * e)
    J_s = S.Integer(1)
    Jsq = S.Integer(1)
    for be, (f, ty) in zip(betas, pr['J']):
        Jsq *= (y - be)**(2 * f)
        if ty == 's':
            J_s *= (y - be)
    qp = S.diff(q, y)
    N_Phi = S.expand(-2 * b * y + 3 * m * q - 6 * y * q * qp)
    # T - Phi = [3 y^(2k+1) J^2 N_T - J_s N_Phi] / (3 y^(2k+1) H_D J^2 J_s)
    Num = S.expand(3 * y**(2 * k + 1) * Jsq * N_T - J_s * N_Phi)
    polys = []
    for al, e in zip(alphas, pr['H']):
        for l in range(2 * e):
            polys.append(S.expand(S.diff(Num, y, l).subs(y, al)))
    Jsp = S.diff(J_s, y)
    for be, (f, ty) in zip(betas, pr['J']):
        if ty == 's':
            polys.append(S.expand((N_T - H_D * Jsp).subs(y, be)))
    PN = S.Poly(N_T, y) if nT else S.Poly(0, y)
    if pr['m'] == 'm0':
        for i in range(2 * k - 2):
            polys.append(PN.coeff_monomial(y**i))
        h0 = S.expand(q / y**k).subs(y, 0)
        HJ0 = S.expand(H_D * J_s).subs(y, 0)
        polys.append(S.expand(PN.coeff_monomial(y**(2 * k - 2)) * 2 * b
                              * (4 * k - 3) + h0**2 * k * HJ0))
    else:
        polys.append(PN.coeff_monomial(y**0))
        polys.append(PN.coeff_monomial(y**1))
    if nT:
        polys.append(S.expand(8 * a_ * nT[-1] - (4 * a_ - 1)))
    if with_fd:
        polys.append(f_d(d))
    abar = []
    if stage == 'P':
        # A = H_D J_s Abar with 4 Abar D_A = C (deg Abar = 2d-2h-s, lc = a)
        C = S.expand(q**2 - 2 * m * q + 4 * b * y)
        D_A = S.expand(H_D * J_s - 2 * y * N_T)
        nbar = 2 * d - 2 * h - s
        abar = list(S.symbols('ab0:%d' % nbar)) if nbar else []
        Abar = a_ * y**nbar + sum(co * y**i for i, co in enumerate(abar))
        Pd = S.Poly(S.expand(4 * Abar * D_A - C), y)
        for i in range(2 * d + 1):
            co = S.expand(Pd.coeff_monomial(y**i))
            if co != 0:
                polys.append(co)
    roots = alphas + betas
    sats = [r1 - r2 for r1, r2 in combinations(roots, 2)] + list(roots)
    if pr['m'] == 'mnz':
        sats.append(m_)
    ws = list(S.symbols('w1:%d' % (len(sats) + 1))) if sats else []
    for wi, s_ in zip(ws, sats):
        polys.append(S.expand(wi * s_ - 1))
    syms = roots + nT + abar + [a_] + ws
    if pr['m'] == 'mnz':
        syms.append(m_)
    polys = [p for p in polys if p != 0]
    return syms, polys


# ------------------------------------ T-route in symmetric class coefficients

def profile_classes(pr):
    """Group roots into classes: contacts by multiplicity e, noncontacts by
    (f, type).  Returns list of dicts {kind, e/f, ty, n, F (monic poly in y
    with unknown coefficients), syms}."""
    classes = []
    from collections import Counter
    for e, n in sorted(Counter(pr['H']).items(), reverse=True):
        syms = list(S.symbols(f'h{e}_0:{n}'))
        F = y**n + sum(s_ * y**i for i, s_ in enumerate(syms))
        classes.append({'kind': 'H', 'e': e, 'ty': 'c', 'n': n, 'F': F,
                        'syms': syms})
    for (f, ty), n in sorted(Counter(pr['J']).items(), reverse=True):
        syms = list(S.symbols(f'j{f}{ty}_0:{n}'))
        F = y**n + sum(s_ * y**i for i, s_ in enumerate(syms))
        classes.append({'kind': 'J', 'e': f, 'ty': ty, 'n': n, 'F': F,
                        'syms': syms})
    return classes


def t_route_system_sym(pr, stage='L', with_fd=True):
    """Same necessary conditions as t_route_system, but every root class is
    represented by its monic class polynomial (symmetric coefficients).
    Conditions become polynomial remainders modulo class polynomials; the
    root-distinctness saturation becomes resultants/discriminants != 0."""
    d, k = pr['d'], pr['k']
    m = S.Integer(0) if pr['m'] == 'm0' else m_
    b = S.Integer(1)
    cl = profile_classes(pr)
    h, s = pr['h'], pr['s']
    q = y**k
    H_D = S.Integer(1)
    J_s = S.Integer(1)
    Jsq = S.Integer(1)
    for C_ in cl:
        q *= C_['F']**C_['e']
        if C_['kind'] == 'H':
            H_D *= C_['F']**(2 * C_['e'])
        else:
            Jsq *= C_['F']**(2 * C_['e'])
            if C_['ty'] == 's':
                J_s *= C_['F']
    q = S.expand(q)
    nT = list(S.symbols('n0:%d' % (2 * h + s))) if 2 * h + s else []
    N_T = sum(n * y**i for i, n in enumerate(nT))
    qp = S.diff(q, y)
    N_Phi = S.expand(-2 * b * y + 3 * m * q - 6 * y * q * qp)
    Num = S.Poly(S.expand(3 * y**(2 * k + 1) * Jsq * N_T - J_s * N_Phi), y)
    polys = []
    for C_ in cl:
        if C_['kind'] == 'H':
            mod = S.Poly(S.expand(C_['F']**(2 * C_['e'])), y)
            rem = Num.rem(mod)
            polys += [S.expand(co) for co in rem.all_coeffs()]
        elif C_['ty'] == 's':
            mod = S.Poly(C_['F'], y)
            rem = S.Poly(S.expand(N_T - H_D * S.diff(J_s, y)), y).rem(mod)
            polys += [S.expand(co) for co in rem.all_coeffs()]
    PN = S.Poly(N_T, y) if nT else S.Poly(0, y)
    if pr['m'] == 'm0':
        for i in range(2 * k - 2):
            polys.append(PN.coeff_monomial(y**i))
        h0 = S.expand(q / y**k).subs(y, 0)
        HJ0 = S.expand(H_D * J_s).subs(y, 0)
        polys.append(S.expand(PN.coeff_monomial(y**(2 * k - 2)) * 2 * b
                              * (4 * k - 3) + h0**2 * k * HJ0))
    else:
        polys.append(PN.coeff_monomial(y**0))
        polys.append(PN.coeff_monomial(y**1))
    if nT:
        polys.append(S.expand(8 * a_ * nT[-1] - (4 * a_ - 1)))
    if with_fd:
        polys.append(f_d(d))
    abar = []
    if stage == 'P':
        C = S.expand(q**2 - 2 * m * q + 4 * b * y)
        D_A = S.expand(H_D * J_s - 2 * y * N_T)
        nbar = 2 * d - 2 * h - s
        abar = list(S.symbols('ab0:%d' % nbar)) if nbar else []
        Abar = a_ * y**nbar + sum(co * y**i for i, co in enumerate(abar))
        Pd = S.Poly(S.expand(4 * Abar * D_A - C), y)
        polys += [S.expand(Pd.coeff_monomial(y**i)) for i in range(2 * d + 1)]
    sats = []
    for C_ in cl:
        F = C_['F']
        sats.append(F.subs(y, 0))
        if C_['n'] >= 2:
            sats.append(S.expand(S.resultant(F, S.diff(F, y), y)))
    for C1, C2 in combinations(cl, 2):
        sats.append(S.expand(S.resultant(C1['F'], C2['F'], y)))
    if pr['m'] == 'mnz':
        sats.append(m_)
    ws = list(S.symbols('w1:%d' % (len(sats) + 1))) if sats else []
    for wi, s_ in zip(ws, sats):
        polys.append(S.expand(wi * s_ - 1))
    syms = []
    for C_ in cl:
        syms += C_['syms']
    syms += nT + abar + [a_] + ws
    if pr['m'] == 'mnz':
        syms.append(m_)
    polys = [p for p in polys if p != 0]
    return syms, polys


# ------------------------------- T-route with N_T eliminated symbolically

def t_route_reduced(pr, with_fd=True):
    """Stage L with the linear unknowns of N_T eliminated over the fraction
    field of the root ring.  Returns (syms, polys, N_T, info): polys are the
    numerators of the origin and infinity conditions, in the roots and a
    (with f_d), plus the saturations; N_T is the explicit numerator of T."""
    d, k = pr['d'], pr['k']
    m = S.Integer(0) if pr['m'] == 'm0' else m_
    b = S.Integer(1)
    alphas, betas, q = profile_roots(pr)
    h, s = pr['h'], pr['s']
    nT = list(S.symbols('n0:%d' % (2 * h + s))) if 2 * h + s else []
    N_T = sum(n * y**i for i, n in enumerate(nT))
    H_D = S.Integer(1)
    for al, e in zip(alphas, pr['H']):
        H_D *= (y - al)**(2 * e)
    J_s = S.Integer(1)
    Jsq = S.Integer(1)
    for be, (f, ty) in zip(betas, pr['J']):
        Jsq *= (y - be)**(2 * f)
        if ty == 's':
            J_s *= (y - be)
    qp = S.diff(q, y)
    N_Phi = S.expand(-2 * b * y + 3 * m * q - 6 * y * q * qp)
    Num = S.expand(3 * y**(2 * k + 1) * Jsq * N_T - J_s * N_Phi)
    lin = []
    for al, e in zip(alphas, pr['H']):
        for l in range(2 * e):
            lin.append(S.expand(S.diff(Num, y, l).subs(y, al)))
    Jsp = S.diff(J_s, y)
    for be, (f, ty) in zip(betas, pr['J']):
        if ty == 's':
            lin.append(S.expand((N_T - H_D * Jsp).subs(y, be)))
    sol = S.solve(lin, nT, dict=True)
    assert len(sol) == 1, 'linear system for N_T not uniquely solvable'
    sol = sol[0]
    assert all(n in sol for n in nT), 'N_T underdetermined'
    N_Tsol = S.together(N_T.subs(sol))
    PN = S.Poly(S.expand(N_T.subs(sol) * 1), y) if nT else S.Poly(0, y)
    conds = []
    if pr['m'] == 'm0':
        for i in range(2 * k - 2):
            conds.append(PN.coeff_monomial(y**i))
        h0 = S.expand(q / y**k).subs(y, 0)
        HJ0 = S.expand(H_D * J_s).subs(y, 0)
        conds.append(PN.coeff_monomial(y**(2 * k - 2)) * 2 * b * (4 * k - 3)
                     + h0**2 * k * HJ0)
    else:
        conds.append(PN.coeff_monomial(y**0))
        conds.append(PN.coeff_monomial(y**1))
    top = PN.coeff_monomial(y**(2 * h + s - 1)) if nT else S.Integer(0)
    conds.append(8 * a_ * top - (4 * a_ - 1))
    polys = []
    dens = []
    for cnd in conds:
        num, den = S.fraction(S.factor(S.together(cnd)))
        polys.append(S.expand(num))
        dens.append(den)
    if with_fd:
        polys.append(f_d(d))
    roots = alphas + betas
    sats = [r1 - r2 for r1, r2 in combinations(roots, 2)] + list(roots)
    if pr['m'] == 'mnz':
        sats.append(m_)
    ws = list(S.symbols('w1:%d' % (len(sats) + 1))) if sats else []
    for wi, s_ in zip(ws, sats):
        polys.append(S.expand(wi * s_ - 1))
    syms = roots + [a_] + ws
    if pr['m'] == 'mnz':
        syms.append(m_)
    polys = [p for p in polys if p != 0]
    return syms, polys, N_Tsol, {'dens': dens, 'conds': conds}
