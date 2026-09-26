#!/usr/bin/env python3
"""bl3 row 8c (b1), (N) leaf (3,7,4): h_N=8,9 and the E3/N window, L0*, proper powers.
Main path: twig recursion + brute-force monomial search. Run: timeout 120 python3 check_hn8.py [HMAX]
 A  twig data 7m1+4m2+m3=h-3 (z=2m, z'=3m), poles by recursion p2=p1+z1, p3=2p2-p1+z2, pN=4p3-p2+z3
 B  window W: a monomial f^i u^j with 4i-19j=-pN and i-5j>=-p3 must exist (for P and for Q)
 C  shape of m (weight -h): j-range of its monomials; can m be a proper power g^k?
 D  L0 caps d_P,d_Q (u^d in P => 5d<=p3, 19d<=pN), immersion filter, L0* test 19*max(3dP,2dQ)>h+15
"""
import sys
from math import gcd

HMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok = ok and bool(cond)


def poles(z, p1):
    p2 = p1 + z[0]
    p3 = 2 * p2 - p1 + z[1]
    pN = 4 * p3 - p2 + z[2]
    return p2, p3, pN


def data(h):
    out = []
    for m1 in range(h):
        for m2 in range(h):
            m3 = h - 3 - 7 * m1 - 4 * m2
            if m3 < 0:
                continue
            m = (m1, m2, m3)
            p = poles(tuple(2 * x for x in m), 2)
            q = poles(tuple(3 * x for x in m), 3)
            assert p[2] == 2 * h and q[2] == 3 * h
            out.append((m, p, q))
    return out


def lead_monos(pN, p3, box=400):
    return [(i, j) for j in range(box) for i in range(4 * box)
            if 4 * i - 19 * j == -pN and i - 5 * j >= -p3]


def m_monos(h, jmax):
    return [(i, j) for j in range(1, jmax + 1) for i in range(0, 20 * jmax + 20)
            if 4 * i - 19 * j == -h]


def proper_power_ks(h, jmax):
    ks = []
    for k in range(2, jmax + 1):
        if h % k:
            continue
        if m_monos(h // k, jmax // k):
            ks.append(k)
    return ks


def cap(p3, pN):
    d = 0
    while 5 * (d + 1) <= p3 and 19 * (d + 1) <= pN:
        d += 1
    return d


def l0_pairs(dPmax, dQmax):
    """immersion: P0',Q0' coprime; so dP=0 => dQ=1, dQ=0 => dP=1."""
    res = []
    for dP in range(dPmax + 1):
        for dQ in range(dQmax + 1):
            if dP == 0 and dQ != 1:
                continue
            if dQ == 0 and dP != 1:
                continue
            res.append((dP, dQ))
    return res


summary = {}
for h in range(7, HMAX + 1):
    for (m, p, q) in data(h):
        LP, LQ = lead_monos(p[2], p[1]), lead_monos(q[2], q[1])
        tag = None
        if not LP or not LQ:
            tag = 'W'  # window kills it
            info = 'LP=%s LQ=%s' % (LP[:2], LQ[:2])
        else:
            jmax = min(max(j for _, j in LP) // 2, max(j for _, j in LQ) // 3)
            mm = m_monos(h, jmax)
            ks = proper_power_ks(h, jmax)
            pairs = l0_pairs(cap(p[1], p[2]), cap(q[1], q[2]))
            canc = [pr for pr in pairs if 3 * pr[0] == 2 * pr[1]]
            weak = [pr for pr in pairs if 3 * pr[0] != 2 * pr[1]
                    and 19 * max(3 * pr[0], 2 * pr[1]) <= h + 15]
            info = 'm-monos=%s ppower-k=%s L0pairs=%s cancel=%s weakD=%s' % (
                mm, ks, pairs, canc, weak)
            if not mm:
                tag = 'W'
            elif ks or canc or weak:
                tag = 'OPEN(' + ','.join((['pp'] if ks else []) + (['canc'] if canc else [])
                                         + (['smallD'] if weak else [])) + ')'
            else:
                tag = 'L0*'
        summary.setdefault(h, []).append((m, tag))
        if h <= 12 or tag.startswith('OPEN'):
            print('h=%d m=%s p=%s q=%s -> %s | %s' % (h, m, p, q, tag, info))

h8 = summary[8]
check(sorted(x[0] for x in h8) == [(0, 0, 5), (0, 1, 1)], 'h=8: exactly two data (0,0,5),(0,1,1)')
check(all(t == 'W' for _, t in h8), 'h=8: both data die at the window (no weight -16 monomial with v_E3>=-p3)')
check(sorted(x[0] for x in summary[9]) == [(0, 0, 6), (0, 1, 2)], 'h=9: exactly two data')
check(all(t == 'W' for _, t in summary[9]), 'h=9: both data die at the window')
check([t for _, t in summary[7]] .count('W') == 1, 'h=7: window kills (0,0,4), leaves (0,1,0) (K7 case)')
# independent-of-TD statement: p_N=16 (or 18) attainable for NO polynomial with p1=2 on this twig
zs = [(a, b, c) for a in range(20) for b in range(20) for c in range(40)
      if poles((a, b, c), 2)[2] == 16]
check(all(not lead_monos(16, poles(z, 2)[1]) for z in zs),
      'p_N=16 fails the window for EVERY twig datum z with p1=2 (TD not needed at h=8 for P)')
z18 = [z for z in [(a, b, c) for a in range(20) for b in range(20) for c in range(40)
                   if poles((a, b, c), 2)[2] == 18] if lead_monos(18, poles(z, 2)[1])]
print('note: p_N=18 passes the window for non-TD z', z18, '(so h=9 uses z=2m)')
check(all(t in ('W', 'L0*') for h in range(7, 14) for _, t in summary[h]),
      'every datum with 7<=h<=13 dies at W or L0*')
check(all(t in ('W', 'L0*') for h in range(15, 19) for _, t in summary[h]),
      'every datum with 15<=h<=18 dies at W or L0*')
opens = {h: [(m, t) for m, t in v if t.startswith('OPEN')] for h, v in summary.items()}
print('SUMMARY h: status of each datum (W=window, L0*=excluded by L0*, OPEN(...)=escape)')
for h in sorted(summary):
    print('  h=%d %s' % (h, summary[h]))
first_open = min(h for h in opens if opens[h])
print('first h with an OPEN datum:', first_open, opens[first_open])
print('ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)
