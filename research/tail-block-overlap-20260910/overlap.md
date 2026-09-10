# The first overlap: forced composition and the next strict band

10 September 2026. AUTHOR PROOFS; independent mathematical review pending.
Continue `first-bands.md` without changing its notation or deleting any
Magnus coefficient. The following statements are over a characteristic-zero
FIELD K. They are not claims about nonreduced universal ideal membership.

## 1. Exact coupled quotient equations

Let deg R=beta+s with 0<s<beta/2 and suppose every high tail vanishes.
The initial-block lemma gives u=a_5!=0, R=LD+E, deg L=s, deg E=2s.
Let F1,F2,F3 be (B3) in the preceding note. Write [X]_+ for the polynomial
part in t at infinity and set

    H=[F2/D]_+, J=[F3/D]_+.

The fixed leading terms give deg F2=3s and deg F3=4s. All statements below
retain their complete lower coefficients. Since deg F3<2beta, polynomial
parts of D S_- and D^2 S_- yield respectively

    F1+H=0,                  H D=F2+J.                    (C1)

These are genuine consequences of high-tail vanishing: S_-=O(t^(-6beta+1)),
so both products have zero polynomial part. Later denominator blocks cannot
contribute to these two polynomial parts, by 2s<beta. At 3s>=beta,

    deg H=k:=3s-beta,          deg J=s+k.                  (C2)

Their leading coefficients are nonzero. In particular H is NOT zero.

For explicit algebra put v=a_4, w=a_3, b=a_8, c=a_7, d=a_2, m_i=a_(-i),
and introduce independent polynomial symbols X,Z. Define

    A0=-9/(20u), B0=-4v/(5u), C0=-6m1/(5u), Z0=-6/(5u),
    E0(X)=A0 X^2+B0 X+C0.

The first equality in (C1) is exactly

    E=E0(L)+Z0 H.                                         (C3)

With this substitution, express F2=f(L)+g1(L)H, where

    f(X)=(2v/3)(E0(X))+(w/2)X+m2+(3/4)X E0(X)+(2b/9)X^2,
    g1(X)=Z0(2v/3+3X/4).

Let F3(X,Z) mean the displayed third block with E=E0(X)+Z0 Z.
Polynomial division with respect to X gives a quotient independent of Z:

    q(X)=(-81X+160bu-72v)/(360u)
        =(A0/2)X+4b/9-v/(5u),
    deg_X(F3(X,Z)-q(X)(f(X)+g1(X)Z))<=2.                  (C4)

The possible remainder monomials have t-weights at most 2s+k after
X=L, Z=H (weights s,k, with k<s). Its X^2 coefficient may depend on Z;
no claim of ordinary total-degree two is being substituted for that weight.
Only the already nonzero u is divided out.

## 2. A useful sharper range: 3s>=beta and 5s<2beta

Here k=3s-beta>=0 and 2k<s. The second equality in (C1) and (C4) imply

    J=H q(L),              H D=F2+H q(L).                (C5)

Proof. Since D=(F2+J)/H,

    F3/D=H F3/(F2+J).

Replacing F2+J by F2 changes this rational function by

    -H F3 J/[F2(F2+J)],

of t-degree k+4s+(s+k)-6s=2k-s<0. It therefore does not change the
polynomial part. By (C4), the remainder in H F3/F2 after H q(L) has
t-degree at most k+(2s+k)-3s=2k-s<0. Its polynomial part also vanishes.
This proves (C5) in the actual field K(t), using strict degree bounds, not
formal cancellation of separate branches.

## Theorem C: the exact first resonance 3s=beta is compositional

Assume beta=3s, s>=1, deg R=4s, and the high tails vanish. Then H=h is a
nonzero scalar in K, (C3) makes E a quadratic polynomial in L, and (C5) gives

    D=phi(L), deg phi=3,       E=psi(L), deg psi=2.        (C6)

All coefficients of phi,psi are in K. No restriction on the lower
coefficients of the degree-s polynomial L has been imposed. If lambda is
its leading coefficient, monicity of D gives lc(phi)=lambda^-3, so all
chosen fractional-power branches agree with composition at infinity.
Consequently

    A=phi(L)^6+L phi(L)+psi(L)

and S is a Laurent series in L with coefficients in K. Its nonnegative
L-powers compose to polynomials in t. If its negative part is nonzero,
its FIRST t-tail order is an integer multiple of s: a nonzero first term
c L^-j has order sj, and later terms cannot cancel that leading term.
This is a statement about the first order, not about every later t-exponent.

For s>=2, 6beta-1=18s-1 is not divisible by s. Thus high-tail vanishing
forces T_(6beta-1)=0. This proves exclusion of the entire first-resonance
forced scalar family for beta=3s>=6, including (beta,deg R)=(9,12).

For s=1 the composition degree is one and the divisibility argument says
nothing. The beta=3,deg R=4 case is NOT excluded by this theorem. It would
be incorrect to suppress this endpoint or call a linear composition a
polynomial degree reduction.

## Theorem D: the next strict band is impossible already at high tails

Assume beta/3<s<2beta/5. Then k=3s-beta>0. Define

    G3=F3-H q(L)D
      =F3(L,H)-q(L)f(L)-H q(L)(g1(L)+q(L)).               (D1)

An exact symbolic expansion has only these monomials in (X,Z):

    X^2 Z, X^2, X Z, X, Z^2, Z, 1.

The coefficient of X^2 Z is

    gamma=243/(1600u^2)=(3/4)A0^2 !=0.                   (D2)

For clarity its derivation uses q_1=A0/2: the coefficient is
(3/4)A0 Z0-(3/4)q_1 Z0-q_1^2 = (3/4)A0^2,
because (3/8)Z0=A0. This coefficient is unaffected by all the other
Magnus parameters. Since 0<k<s, X^2 Z has strictly greater t-weight than
every other monomial listed. Therefore

    deg G3=2s+k, lc(G3)=gamma lc(H)lc(L)^2 !=0.            (D3)

Let F4 denote the next denominator block; its complete numerator is

    F4=(a_2/3)E+(a_1/6)L+a_-4+(2a_8/9)E^2
           +(7a_7/36)LE,

and has degree at most 4s. Using (C5), the negative series becomes

    S_-=G3/D^3+F4/D^4+F5/D^5+... .                       (D4)

All later blocks are lower order; for example deg F5<=4s and terms with
three L/E factors start at denominator six. The first term in (D4) has
order 3beta-(2s+k)=4beta-5s. The F4 term starts no earlier than
4beta-4s, which is strictly later. Hence

    T_(4beta-5s)=gamma lc(H)lc(L)^2 !=0,                  (D5)

contrary to high-tail vanishing. The index is positive and at most
6beta-2 throughout this integer range. This proves the whole-band
exclusion, including (beta,s)=(11,4), i.e. deg R=15.

Equivalently one may take polynomial parts of D^3 S_-: G3 has degree
2s+k, whereas [F4/D]_+ has degree at most s+k, and later blocks are
negative. The degree mismatch gives the same contradiction.

## Combined consequence and exact stopping boundary

For beta>=4, Theorems A--D exclude the forced scalar system for

    deg R<7beta/5.                                       (D6)

The range is strict. For beta=9 this covers all deg R<=12; for beta=11
it covers all deg R<=15. It also retains zero and constant remainders.
For beta=2,3 only the separately stated A/B ranges apply unless a further
argument is supplied. All these statements are at fixed p=6,q=9.

At 5s=2beta the two rational remainders used in (C5) have degree zero,
not negative; at 5s>2beta they may have positive polynomial parts. Thus
J=H q(L) may no longer be asserted. The next carry

    W=J-H q(L)

must be retained. Its general upper degree bound is 5s-2beta, derived by
the same rational-difference calculation without discarding polynomial
parts. No conclusion that W=0 follows there. The next uncovered campaign
degrees are 13 for beta9 and 16 for beta11, with carry bounds 2 and 3.
The approximate-root remainder of a general A can still have degree up to
5beta-1, so (D6) is not a universal residual-sector exclusion.

## Exact control: the next carry cannot be discarded

At beta=5,s=2 (the boundary 5s=2beta), take

    L=t^2-3, H=(9/2)t, E=6L^2+16H,
    D=((L^3+27)/t)+15L
      =t^5-9t^3+15t^2+27t-45,
    R=LD+E, a_9=1, a_5=-3/40,

and set the other effective a_r to zero for this CONTROL only. The quotient
(L^3+27)/t is polynomial. Direct monic division gives

    F1=-H, F2+J=HD, q(L)=3L,
    J=H q(L)+243/2.

Thus the two coupled equations (C1) hold exactly, while W=243/2 is nonzero.
The first ten tails vanish; the first nonzero tail is T_12=729/2. This is
NOT a full high-tail or forced scalar solution. It refutes only extension
of the implication (C1)=>(C5) to 5s=2beta without its missing degree term.
It supplies an explicit mathematical stopping control, not an unresolved
numerical test or evidence against the all-coefficient statements above.

## Evidence and nonclaims

The checker includes exact rational composed controls satisfying the first
two block equations (not the whole tail system), and nonconstant-H controls
whose first nonzero tail is exactly (D5). A separate symbolic calculation
checks (C4), the monomial support of (D1), and coefficient (D2) with all
parameters retained. These are self-audits, not an independent reviewer.

There is no scalar survivor in the two requested overlap families under
the stated full high-tail hypotheses, so no descent test of such a survivor
is claimed. Published and explicit scalar survivors outside these hypotheses
remain mandatory controls, as recorded in first-bands.md. No normalization,
source-root cover, or original-plane Keller counterexample is inferred from
these one-variable scalar calculations.
