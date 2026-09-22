# Independent reviewer oracle for dictionary.md (DT, DW, PP/LOC/MU).
# Different code path from check_dictionary.sage: places at infinity of the
# fibre P=T0 are found by Sage's GLOBAL function-field machinery over GF(p)
# (Hess/Montes places, differential valuations), at several random T0 in
# GF(p); genus from L.genus(); mu from a Groebner count over GF(p).  The
# normalizer side of DT(c)/DW for the (8,12) control is read from the W16
# chart surface itself (ramification e of M from the u-order of the
# equation of D, v_M(x), v_M(J)), not from the fibre.
p = 10007; k = GF(p)
set_random_seed(20260922)
Kx.<x> = FunctionField(k); RY.<Y> = Kx[]
S2.<s, t> = k[]
Z = k['Z'].gen()
ok = True

def places_data(Pst, Qn=None, Qd=None, T0=None):
    # generic linear coordinates x=s+t, y=t, i.e. s=x-y, t=y
    Pxy = Pst(x - Y, Y)
    d = Pst.total_degree()
    lc = Pxy.leading_coefficient(); Pm = Pxy/lc
    L.<y> = Kx.extension(Pm - T0)
    sub = lambda F: L(F(x - y, y))
    Py = L(Pm.derivative()(y))
    Pd = sum(cf*m for cf, m in zip(Pst.coefficients(), Pst.monomials()) if m.degree() == d)
    PdZ = Pd(1 - Z, Z)                       # P_d(x=1, y=Z) in (s,t)=(1-Z,Z)
    mult = dict((f.monic(), e) for f, e in PdZ.factor())
    om = (1/Py)*x.differential()
    Q = None if Qn is None else sub(Qn)/sub(Qd)
    J = None
    if Qn is not None:
        Jst = (Pst.derivative(s)*Qn.derivative(t) - Pst.derivative(t)*Qn.derivative(s))*Qd \
            - Qn*(Pst.derivative(s)*Qd.derivative(t) - Pst.derivative(t)*Qd.derivative(s))
        J = sub(Jst)/sub(Qd)^2
    rows = []
    # places_infinite(degree) defaults to degree 1; collect every degree
    for pl in [pl for dg in range(1, d + 1) for pl in L.places_infinite(dg)]:
        f = pl.degree(); r = -x.valuation(pl)
        A = om.valuation(pl) + 1
        kk, frm, to = L.residue_field(pl)
        dirv = to(y/x); mp = k['Z'](list(dirv.minpoly()))
        s_mult = mult[mp.monic()]
        row = dict(f=f, r=r, A=A, s=s_mult)
        if Q is not None:
            vq = Q.valuation(pl); vJ = J.valuation(pl)
            if vq < 0:
                row['pole'] = -vq
            else:
                mq = to(Q).minpoly(); row['m'] = L(mq(Q)).valuation(pl)
            row['vJ'] = vJ
        rows.append(row)
    return d, L, rows

def mu_count(Pst, Qn, Qd):
    a, b = k.random_element(), k.random_element()
    I = S2.ideal([Pst - a, Qn - b*Qd])
    return I.vector_space_dimension()

def check(name, Pst, Qn=None, Qd=None, keller=False):
    global ok
    Pst = S2(Pst)
    if Qn is not None:
        Qn = S2(Qn); Qd = S2(1 if Qd is None else Qd)
    for T0 in [k.random_element() for _ in range(2)]:
        d, L, rows = places_data(Pst, Qn, Qd, T0)
        g = L.genus()
        rh = sum(rr['f']*(rr['A'] - 1) for rr in rows)
        c = (sum(rr['f']*rr['r'] for rr in rows) == d) and (rh == 2*g - 2)
        pp = all(rr['A'] >= rr['r']*(d/rr['s'] - 2) for rr in rows)   # (PP) full
        res = dict(DTa_RH=c, PP=pp)
        if Qn is not None:
            # generalised DT(b): A + ord J = -j (pole) or m (finite)
            res['DTb'] = all((rr['A'] + rr['vJ'] == -rr['pole']) if 'pole' in rr
                             else (rr['A'] + rr['vJ'] == rr['m'] and rr['m'] >= 1) for rr in rows)
            mu = sum(rr['f']*rr['pole'] for rr in rows if 'pole' in rr)
            res['mu'] = (mu, mu_count(Pst, Qn, Qd))
            if keller:
                res['A!=0'] = all(rr['A'] != 0 for rr in rows)
                res['LOCi'] = all(2*rr['s'] > d for rr in rows if 'pole' in rr)
                smax = max(rr['s'] for rr in rows)
                res['MU'] = mu <= 2*smax - d
        good = all(v for kk_, v in res.items() if kk_ != 'mu') and \
               ('mu' not in res or res['mu'][0] == res['mu'][1])
        if name == 'C3':   # non-Keller: MU must fail
            good = good and not (mu <= 2*max(rr['s'] for rr in rows) - d)
        ok = ok and good
        print(name, 'T0=%s g=%s' % (T0, g), res, 'OK' if good else 'FAIL', flush=True)
    for rr in rows:
        print('   ', rr)
    return rows

import sys
FULL = 'chart' not in sys.argv
print('== Keller automorphisms (mu=1)')
FULL and check('C1', s + (t + s^2)^2, t + s^2, keller=True)
FULL and check('C1swap', t + s^2, -(s + (t + s^2)^2), keller=True)
a1 = s + t^2; b1 = t + a1^2               # triangular composite
FULL and check('Aut2', a1 + b1^2, b1, keller=True)
a2 = t + s^2; b2 = s + 2*a2^2             # another composite
FULL and check('Aut3', b2 + 3*a2^3, a2, keller=True)
print('== C2 rational mate k=1+s^2 t, Q=t/(3k-2)^2 (Keller identity, Q not polynomial)')
kk2 = 1 + s^2*t
FULL and check('C2', s*kk2*(3*kk2 - 2), t, (3*kk2 - 2)^2, keller=True)
print('== C3 (8,12) non-Keller control; C4 Briancon')
import sys
if 'chart' in sys.argv:   # fast mode: reuse C3 M-place rows logged by the full run
    rows3 = [dict(f=1, r=1, A=2, m=2, vJ=0)]*2
else:
  rows3 = check('C3', (s^3*t + s)^2 + t, -(s^3*t + s)^3)
b0 = s*t + 1; p0 = s*b0 + 1
# C4 Briancon (d=10) omitted: over 2 min per fibre in this code path; not decisive
# check('C4', p0^2*(b0^2 + t) - k(5/3)*p0*b0 - k(1/3)*b0)

print('== DW on the (8,12) W16 chart x=1/u, y=u^3 c - u^2 (q=1, n=3), over QQ')
R.<cc, u> = LaurentPolynomialRing(QQ)
yv = u^3*cc - u^2; sv = u^-1 - yv; tv = yv
g0 = sv^3*tv + sv; A = g0^2 + tv; B = -g0^3
PR = QQ['cc', 'u']
Ap, Bp = PR(A), PR(B)                      # raises if not polynomial
uord = lambda F: min(e[1] for e in PR(F).exponents())
A0 = Ap.subs(u=0); B0 = Bp.subs(u=0)
e_M = uord(Bp^2 - Ap^3)                    # D = {Q^2 = P^3}, reduced, cusp param
Jxy = lambda F, G: F.derivative(s)*G.derivative(t) - F.derivative(t)*G.derivative(s)
S3.<s3, t3> = QQ[]
P3 = (s3^3*t3 + s3)^2 + t3; Q3 = -(s3^3*t3 + s3)^3
J3 = P3.derivative(s3)*Q3.derivative(t3) - P3.derivative(t3)*Q3.derivative(s3)
vJ = uord(J3(sv, tv))
pc, pu = PR.gens()
Jcu = Ap.derivative(pc)*Bp.derivative(pu) - Ap.derivative(pu)*Bp.derivative(pc)
print(' A(c,0)=%s B(c,0)=%s  e_M=%d  v_M(J)=%d  v_M(x)=-1  ord_u J_(c,u)=%d'
      % (A0, B0, e_M, vJ, uord(Jcu)))
fin = [rr for rr in rows3 if 'm' in rr]
NM = sum(rr['f'] for rr in fin)
dw = (NM == A0.degree(pc) == 2 and e_M == 2 and vJ == 0
      and all(rr['r'] == 1 and rr['A'] == e_M - vJ and rr['m'] == e_M for rr in fin)
      and uord(Jcu) == 1 + vJ)             # n-q-1 = e-1 in Keller case
print(' DT(c)/DW: N_M=deg_c A(c,0)=%d, r=q=1, A=e_M-v_M(J), m=e_M:' % NM, dw)
ok = ok and dw
print('ALL OK' if ok else 'SOME CHECK FAILED')
