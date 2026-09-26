# Exact singular census for C = (t^3-3t, q(t)), deg q = s coprime to 3 (so delta_aff = s-1).
# Disc_y(f)(x), f = Res_t(p-x, y-q): mult at x=-2 is 2k_+ + 1 (A_{2k_+} at t=+1, k=0 smooth vertical),
# at x=+2 it is 2k_- + 1, provided q(1)!=q(-2), q(-1)!=q(2). The class hypotheses (ordinary nodes, distinct
# fibres) hold iff the other roots are N = s-1-k_+-k_- distinct roots of multiplicity exactly 2.
# Real criterion (R) for real q: Rt(t) = Res_u(Dp,Dq)/p'^2 has no real root in (-1,1).
import sys
K.<I> = QuadraticField(-1)
R.<t,u,x,y> = K[]
def census(name, q):
    p = t^3-3*t
    s = q.degree(t)
    f = (p - x).resultant(y - q, t)
    D = f.discriminant(y).univariate_polynomial()
    fac = D.squarefree_decomposition()
    mults = {}
    for g,e in fac:
        for r in [g]:
            mults.setdefault(e,0); mults[e] += g.degree()
    xx = D.parent().gen()
    mm = D.valuation(xx+2); mp = D.valuation(xx-2)
    kplus = (mm-1)//2; kminus = (mp-1)//2
    qq = lambda v: q.subs(t=v)
    third_ok = (qq(1)!=qq(-2)) and (qq(-1)!=qq(2))
    other = D // ((xx+2)^mm*(xx-2)^mp)
    osq = other.squarefree_decomposition()
    N = s-1-kplus-kminus
    ok = third_ok and all(e==2 for g,e in osq) and sum(g.degree() for g,e in osq)==N and gcd(s,3)==1
    print(name, 's=%d'%s, 'k_+=%d k_-=%d'%(kplus,kminus), 'mult(-2)=%d mult(2)=%d'%(mm,mp),
          'other roots (mult:count)', [(e,g.degree()) for g,e in osq], 'N expected', N, 'third-point-ok', third_ok,
          'CLASS-HYPOTHESES', ok)
    return ok
def realcrit(name, q):
    S.<T,U> = QQ[]
    qc = q.subs(u=0,x=0,y=0)
    try:
        qr = S(str(qc).replace('t','T'))
    except Exception:
        print(name,'not real'); return None
    p = T^3-3*T
    Dp = (p - p.subs(T=U))//(T-U); Dq = (qr - qr.subs(T=U))//(T-U)
    P1 = QQ['T1']
    Rr = Dp.resultant(Dq, U).univariate_polynomial(P1)
    pp = (3*T^2-3).univariate_polynomial(P1)
    while Rr % pp == 0: Rr = Rr // pp
    rr = [r for r,_ in Rr.roots(RR) if -1 < r < 1]
    rr_all = [r for r,_ in Rr.roots(RR)]
    print(name, 'real node params', ['%.4f'%r for r in rr_all], 'in (-1,1):', len(rr), '=> (R)', len(rr)==0)
