# Simultaneous prefixes and the exact boundary of finite-row duals

Status: AUTHOR-PROOF for the all-index arguments; EXACT-COMPUTATION for the separate replays. Recovered from the preceding local continuation, not claimed as new resumption mathematics. Independent review pending. Terminal: OPEN. Checker: verify_continuation.py, prefix, cas and dual sections.

## 1. Entire polynomial counterfamilies to fixed-prefix inference

Let H=x^3*y^5+x*y^3. For arbitrary 2<=r<s, gcd(r,s)=1, set

    F1=(H^r+x+y, H^s+x+2y),
    F2=(H^r+x+y, H^s+y+H^r).

Their full native Jacobians are

    J(F1)=1+rH^(r-1)(2H_x-H_y)+sH^(s-1)(H_y-H_x),
    J(F2)=1+rH^(r-1)H_y+sH^(s-1)(H_y-H_x).            (1)

Both have exactly the closed RNS rectangles (3r,5r), (3s,5s), northeast coefficients one, complete monomial boundary roots a=y^5,b=x^3, and zero first ordinary lower x/y rows. Positive supports are primitive: linear terms suffice except for Q in F2, whose x-exponents include r and s and whose y-linear term is present. The first signed face is slope one: under x=tau X,y=tau^(-1), H=tau^(-2)X(X^2+1), so the face polynomials are [X(X^2+1)]^r and [X(X^2+1)]^s. All nonzero roots are repeated.

Both Jacobians have constant coefficient one, equal one on BOTH whole affine axes, and satisfy H^(r-1)|(J-1). In F2 the lower pair has

    J(x+y,y+H^r)=1+rH^(r-1)(H_y-H_x),                 (2)

which is not constant. Thus lower-Keller congruence is not equality even with these exact support, face and axis properties.

The defect in either (1) has exact x-degree 3s and y-degree 5s. In particular

    [x^(3s)y^(5s-1)](J-1)=5s,
    [x^(3s-1)y^(5s)](J-1)=-3s.                       (3)

The r-terms have strictly smaller bidegrees, so cannot cancel them. The highest potential Jacobian rows of the rectangles are x^(3(r+s)-1) and y^(5(r+s)-1). Therefore precisely the first 3r-1 and 5r-1 rows, respectively, vanish before a nonzero row appears. Choosing r arbitrarily large and s=r+1 passes any FIXED simultaneous prefix while violating (3). This is an all-index proof, not extrapolation from sampled r,s.

The full corrected endpoints are NOT asserted for these controls. They do not refute a theorem genuinely using all native rows. Their axes are injectively parametrized; the stronger nodal-axis control in note 11 removes that weakness and retains gcd(u,v)>=3.

## 2. Exact CAS pilot, and one definitive undeclared column

Source: worker/r17-rns-cas-union-20260917 at 3c087fa484768899692488f0e2b5db06a9870959, research/r17-rns-cas-union-20260917/pilot-obstruction.md.

For P=x^4*y^6+x+y+cxy+d*x^2*y^3, its functional L uses the following nonzero row weights:

    (0,0):1, (3,6):-1/4, (4,5):-1/6,
    (5,9):d/8, (6,8):d/12, (6,11):c/8, (6,12):7/40,
    (7,10):-c/24, (7,12):-d^2/16, (8,10):1/12,
    (8,11):-d^2/24, (8,14):-7cd/48, (9,13):cd/16.

It annihilates J(P,x^k y^ell) for all 0<=k<=6, 0<=ell<=9, identically in c,d, and L(1)=1. The published checker independently differentiates all 70 columns, checks a separate monomial convolution, and rejects deletion of the (3,6) weight. No exceptional parameter is divided out.

For the SAME functional, however,

    L(J(P,x^6*y^13))=91/40.                          (4)

Only the x-linear term of P contributes to a supported row: 13 times 7/40 at (6,12). All other resulting rows have weight zero. This parameter-independent witness rules out extending that functional unchanged to unrestricted mate support. Its original 70-column theorem is preserved.

## 3. Universal finite-local-dual obstruction

**Theorem F.** If P in C[x,y] has dP(0)!=0, then for each N>=0 there is a polynomial Q_N of total degree at most N+1 with

    J(P,Q_N)=1 modulo (x,y)^(N+1).                   (5)

Consequently no linear functional L supported on finitely many Taylor coefficient rows at the origin can have L(1)!=0 and annihilate J(P,Q) for EVERY polynomial Q with unrestricted support. Its coefficients may depend arbitrarily on P.

**Constructive proof.** Write the nonzero linear part of P as P1=ax+by. Choose s=P1 and t=y/a if a!=0; otherwise choose t=-x/b. In either case J(s,t)=1 and J(P1,f)=partial_t f.

Start with Q=t. Suppose the residual 1-J(P,Q) vanishes in degrees below n, and let R_n(s,t) be its homogeneous degree-n part. Add the coefficientwise polynomial integral

    C_(n+1)(s,t)=integral_0^t R_n(s,z) dz.

It is homogeneous of degree n+1 and J(P1,C_(n+1))=R_n. A homogeneous part of P of degree k>=2 brackets with this correction only in degree k+n-1>=n+1. Thus no lower row is changed. Iterating through degree N proves (5) and its degree cap using only polynomial operations in characteristic zero.

If L uses rows of total degree at most N, (5) gives L(J(P,Q_N))=L(1), contradicting the proposed annihilation. QED.

If a native mate rectangle contains all monomials of degree at most M, a normalized annihilator of that entire rectangle must use at least one coefficient row of degree >=M: otherwise use (5) with N=M-1. For the RNS mate rectangle one may take M=min(su,sv). This does NOT rule out a finite formula whose row locations depend on the input indices and whose native support cap is proved.

The critical-origin guard is indispensable. If dP(0)=0, evaluation at zero annihilates every J(P,Q). Evaluation at a different critical point generally uses infinitely many Taylor rows at zero; Theorem F does not prohibit that nonlocal functional.

## 4. Concrete polynomial primitive beyond the certified cap

At c=d=0 in the pilot, the checker constructs Q_local=y+Q10+Q19, with

    Q10=-4x^3y^7/7-3x^2y^8/14-xy^9/21-y^10/210,
    Q19=40x^6y^13/91+45x^5y^14/91+71x^4y^15/273
          +x^3y^16/13+3x^2y^17/221+xy^18/663+y^19/12597.

The first nonzero residual J(P,Q_local)-1 has total degree 27 and the specialized pilot functional gives L(J(P,Q_local))=1. The residual is NOT zero, and Q_local lies outside the certified y-degree-nine cap. This is an exact diagnostic, not a mate or counterexample.

## 5. Stop-list verdict

REFUTED at the displayed scope: congruence plus finite face/axis data implies lower-Keller equality; the existing pilot dual is unrestricted; a finite local Taylor-row annihilator at a nonsingular origin can be normalized on one and valid for all polynomial mates.

Not refuted: a support-dependent full native certificate, a nonlocal functional, an actual affine-critical-point producer, or a literal BP/RB/conductor adapter. None is supplied here. Every full RNS equation and both actual endpoints remain required.

OPEN
