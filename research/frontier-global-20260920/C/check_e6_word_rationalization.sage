from sage.all import *
import sage.schemes.curves.zariski_vankampen as zvk

orig_fs = zvk.followstrand
orig_bfp = zvk.braid_from_piecewise
returned = []
records = []
raw_records = []

def fs(*args, **kw):
    out = orig_fs(*args, **kw)
    returned.append(out)
    return out

def bfp(L):
    records.append(L)
    if len(L) == 5 and any(len(s) > 2 for s in L):
        raw_records.append([[(v[0].exact_rational(), v[1].exact_rational(),
                              v[2].exact_rational()) for v in s]
                             for s in returned[-5:]])
    else:
        raw_records.append(None)
    return orig_bfp(L)

zvk.followstrand = fs
zvk.braid_from_piecewise = bfp
exec(compile(open('research/frontier-global-20260920/C/check_e6_word_certification.sage').read(),
             'research/frontier-global-20260920/C/check_e6_word_certification.sage', 'exec'), globals())

maxerr = QQ(0)
maxerr_row = None
for strand in returned:
    for row in strand:
        for k in (0, 1, 2):
            q = QQ(row[k])
            e = abs(q - row[k].exact_rational())
            if e > maxerr:
                maxerr, maxerr_row = e, (k, row[k], q)

def at(strand, t):
    t = QQ(t)
    j = next(j for j in range(1, len(strand)) if QQ(strand[j][0]) >= t)
    while j < len(strand)-1 and QQ(strand[j][0]) == t:
        j += 1
    aa, bb = strand[j-1], strand[j]
    u = (t-QQ(aa[0]))/(QQ(bb[0])-QQ(aa[0]))
    return (QQ(aa[1])+(QQ(bb[1])-QQ(aa[1]))*u,
            QQ(aa[2])+(QQ(bb[2])-QQ(aa[2]))*u)

def min_pair_sq(L):
    times = sorted(set(QQ(v[0]) for s in L for v in s))
    best = None
    for ta, tb in zip(times[:-1], times[1:]):
        for i in range(len(L)):
            ai, bi = at(L[i], ta), at(L[i], tb)
            for j in range(i):
                aj, bj = at(L[j], ta), at(L[j], tb)
                d0 = (ai[0]-aj[0]) + I*(ai[1]-aj[1])
                d1 = (bi[0]-bj[0]) + I*(bi[1]-bj[1])
                dd = d1-d0
                if dd == 0:
                    u = QQ(0)
                else:
                    u = -((d0*dd.conjugate()).real())/(dd*dd.conjugate()).real()
                    u = max(QQ(0), min(QQ(1), u))
                d = d0 + u*dd
                dsq = d.real()^2 + d.imag()^2
                if best is None or dsq < best:
                    best = dsq
    return best

def min_pair_sq_raw(L):
    # Same exact piecewise calculation, with MPFR values represented by their
    # exact dyadic rationals before Sage's QQ conversion.
    return min_pair_sq(L)

minsep = None
minsep_raw = None
central_idx = 0
for L in records:
    q = min_pair_sq(L)
    if minsep is None or q < minsep:
        minsep = q
    if raw_records[central_idx] is not None:
        rq = min_pair_sq_raw(raw_records[central_idx])
        if minsep_raw is None or rq < minsep_raw:
            minsep_raw = rq
    central_idx += 1

mindt = None
for L in records:
    ts = sorted(set(QQ(v[0]) for s in L for v in s))
    for a, b in zip(ts[:-1], ts[1:]):
        d = b-a
        if mindt is None or d < mindt:
            mindt = d

print('followstrand calls:', len(returned))
print('braid_from_piecewise calls:', len(records))
print('max MPFR-to-QQ coordinate error:', maxerr)
print('max error decimal:', RR(maxerr))
print('minimum exact rational pair separation squared:', minsep)
print('minimum separation decimal:', RR(sqrt(minsep)))
print('minimum raw-MPFR separation squared:', minsep_raw)
print('minimum raw-MPFR separation decimal:', RR(sqrt(minsep_raw)))
print('minimum PL breakpoint spacing:', mindt, 'decimal:', RR(mindt))
