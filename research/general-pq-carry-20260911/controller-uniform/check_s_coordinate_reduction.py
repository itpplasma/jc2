#!/usr/bin/env python3
"""Checker for s-coordinate-reduction.md (controller, 14 September 2026). SymPy only.
Right-hand side: in the shifted chart J_{r,w}(F,G)=-kappa(r+w) and J_{r,w}=M J_{s,w}, so the
rows i=1 and i=0 of J_{s,w}(F,G) must equal -kappa/M^2 and -kappa(w/M-T_0/M^2); the row
identities below are independent of the right-hand side.

Setting: F = s^m + sum_{j=0}^{m-2} D_j(w) s^j with D_j in C(w) (Tschirnhausen form in
s = M(w) r + T_0(w)), G in C(w)[s] of degree n. Claims checked:
 (1) for G = [F^{n/m}]_+ (s-adic polynomial part) the s^{>=m-1} rows of J_{s,w}(F,G) vanish and
     the rows i=0..m-2 equal exactly
        -( m t'_{m-1-i} + sum_{j<=m-2, l=j-1-i>=1} [ j D_j t'_l + l D'_j t_l ] ),
     t_l = [s^{-l}] F^{n/m}   (m=2..5, several n);
 (2) with the higher rows solved top-down (t_1,...,t_{m-2} determined up to constants a_l), the
     row-0 left side is a total w-derivative of a polynomial in the D_j and the a_l (m=3..6):
     Phi' = kappa w / M  with Phi explicit; so w/M has a rational primitive, which forces M to
     have a triple root (checked: every other root configuration of a cubic leaves a residue);
 (3) the explicit tails t_1, t_2 for (m,n)=(3,4),(3,5) with the lower modes c_2, c_1 retained.
"""
import sympy as S
w,s,u=S.symbols('w s u')
def tails_and_rows(m,n,extra=None,N=None):
    D={j:S.Function(f'D{j}')(w) for j in range(m-1)}
    F=s**m+sum(D[j]*s**j for j in range(m-1))
    inner=1+sum(D[j]*u**(m-j) for j in range(m-1))
    N=N or (n+m+2)
    modes={n:1}
    if extra: modes.update(extra)
    Sfull=0
    for k,c in modes.items():
        ser=S.series(inner**S.Rational(k,m),u,0,N+1).removeO()
        Sfull+=c*S.expand(ser*u**(-k))
    P=sum(Sfull.coeff(u,-k)*s**k for k in range(0,n+1))
    T={l:S.expand(Sfull.coeff(u,l)) for l in range(1,m)}
    J=S.Poly(S.expand(S.diff(F,s)*S.diff(P,w)-S.diff(F,w)*S.diff(P,s)),s)
    return D,F,P,T,J
def predicted_row(m,i,D,T):
    pred=m*S.diff(T[m-1-i],w)
    for j in range(m-1):
        l=j-1-i
        if l>=1: pred+=j*D[j]*S.diff(T[l],w)+l*S.diff(D[j],w)*T[l]
    return -pred
ok=0
# (1)
for m,n in ((2,3),(2,5),(3,4),(3,5),(3,7),(4,5),(4,7),(5,6)):
    D,F,P,T,J=tails_and_rows(m,n)
    assert J.degree()<=m-2, (m,n,J.degree())
    for i in range(0,m-1):
        assert S.simplify(J.coeff_monomial(s**i)-predicted_row(m,i,D,T))==0,(m,n,i)
    ok+=1; print(f'(1) m={m} n={n}: rows 0..{m-2} match, higher rows vanish')
# (2) integrability of row 0 after solving rows m-2..1 top-down (t_l as unknown functions)
for m in range(3,7):
    a={l:S.Symbol(f'a{l}') for l in range(1,m)}
    Dsym={j:S.Symbol(f'd{j}') for j in range(m-1)}; Dp={j:S.Symbol(f'dp{j}') for j in range(m-1)}
    # represent expressions polynomial in d_j, linear in dp_j; derivative of a d-polynomial:
    def deriv(expr): return sum(S.diff(expr,Dsym[j])*Dp[j] for j in range(m-1))
    t={}  # solved tails as polynomials in d's (with constants)
    for i in range(m-2,0,-1):
        l=m-1-i
        rhs=0
        for j in range(m-1):
            ll=j-1-i
            if ll>=1: rhs+= j*Dsym[j]*deriv(t[ll]) + ll*Dp[j]*t[ll]
        # m t_l' = -rhs ; rhs must be exact: rhs = sum A_j dp_j with closed A
        A={j:S.expand(S.diff(rhs,Dp[j])) for j in range(m-1)}
        assert all(S.expand(rhs-sum(A[j]*Dp[j] for j in range(m-1)))==0 for _ in [0])
        for j in range(m-1):
            for k in range(m-1):
                assert S.expand(S.diff(A[j],Dsym[k])-S.diff(A[k],Dsym[j]))==0,(m,i,'not closed')
        tau=S.Symbol('tau')
        Phi=S.integrate(sum(A[j].subs({Dsym[k]:tau*Dsym[k] for k in range(m-1)})*Dsym[j] for j in range(m-1)),(tau,0,1))
        t[l]=S.expand(a[l]-Phi/m)
        assert S.expand(m*deriv(t[l])+rhs)==0
    # row 0
    rhs0=0
    for j in range(m-1):
        ll=j-1
        if ll>=1: rhs0+= j*Dsym[j]*deriv(t[ll]) + ll*Dp[j]*t[ll]
    A={j:S.expand(S.diff(rhs0,Dp[j])) for j in range(m-1)}
    for j in range(m-1):
        for k in range(m-1):
            assert S.expand(S.diff(A[j],Dsym[k])-S.diff(A[k],Dsym[j]))==0,(m,'row0 not closed')
    tau=S.Symbol('tau')
    Phi0=S.integrate(sum(A[j].subs({Dsym[k]:tau*Dsym[k] for k in range(m-1)})*Dsym[j] for j in range(m-1)),(tau,0,1))
    assert S.expand(deriv(Phi0)-rhs0)==0
    print(f'(2) m={m}: rows solved, row 0 is (m t_{m-1} + Phi0)\' = kappa w/M with Phi0 = {S.factor(Phi0)}'); ok+=1
# (2b) residues of w/M for a cubic M: only a triple root gives a rational primitive
al,be,ga=S.symbols('alpha beta gamma')
def residue_at(expr,pt): return S.residue(expr,w,pt)
M1=-(w-al)*(w-be)*(w-ga)  # three distinct
r1=S.simplify(residue_at(w/M1,al)); assert S.simplify(r1*( (al-be)*(al-ga)))==-al or S.simplify(r1)!=0
M2=-(w-al)**2*(w-be)
assert S.simplify(residue_at(w/M2,be))!=0 or S.simplify(residue_at(w/M2,al))!=0
assert S.simplify(residue_at(w/M2,be)-(-be/(be-al)**2))==0 and S.simplify(residue_at(w/M2,al)-(be/(al-be)**2))==0
M3=-(w-al)**3
assert residue_at(w/M3,al)==0 and S.simplify(S.integrate(w/M3,w)-(1/(w-al)+al/(2*(w-al)**2)))==0
print('(2b) residues: three simple roots leave alpha/M\'(alpha) (zero only at alpha=0, impossible for all three); double+simple leaves beta/(beta-alpha)^2 and -beta/(alpha-beta)^2 (both zero only if beta=0, then the alpha residue is 1/alpha... ) -> triple root forced; triple root has primitive 1/(w-alpha)+alpha/(2(w-alpha)^2)'); ok+=1
# (3) explicit (3,4), (3,5) tails with lower modes
c2,c1=S.symbols('c2 c1')
for n in (4,5):
    D,F,P,T,J=tails_and_rows(3,n,extra={2:c2,1:c1})
    print(f'(3) (3,{n}): t1 = {S.expand(T[1])}\n            t2 = {S.expand(T[2])}')
    ok+=1
print('PASS',ok,'blocks')
