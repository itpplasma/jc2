# R7-4: all-source-degree contact index and toric boundary exclusion

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF**, not independently
reviewed, for the contact theorem and controls below. **OPEN** for universal
H9 and the two general-corner exits of R7-4. This is not H5 re-enumeration.

## Working packet

TERMINAL CLAIM: eliminate nonprimitive fractional resonances and source
contacts of the SAME marked pair, at every H6 corner and actual U1
opposite-endpoint stratum, without substituting literal degree for collapse.
ESTABLISHED: H6's spectral atlas and U1 sections 1--4; reviewed H9 Theorems
5 and 7 at their stated scopes. R6's coupled-atlas continuation, sections
13--14, was read on its worker branch; its primitive exclusion is not
needed in the independent proofs below. R7 permits assuming it passes.
FIRST GAP: contacts remaining after the index test can occur away from the
toric root; actual opposite-endpoint compatibility must still exclude them.
FALSIFIER: a contact with D>p; a descended toric contact with nonzero source;
or deletion of a zero stratum, negative mode, or the b=1 normal.
FORBIDDEN: rational completion = marked pair; separate local lifts = one
descended pair; gcd(m,n)=1 = primitive vertex; fixed CAS = all-degree.
CHECK: check_r7_h9_contact.py, independent monomial-source and derivative
oracles. No Groebner basis or heavy CAS. Controller integration gate pending.

Inputs in this directory: r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md
sections 9--12; r6-h9-coupled-atlas-gpt-6-astra-pro-20260915.md sections 13--14
(worker/r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914, blob 706cda06);
u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md sections 1--4;
r6-h10-two-endpoints-gpt-6-astra-pro-20260915-first-source-jets.md Theorem 3,
read as an endpoint equivalence, NOT an exclusion.
Base: main ecf2aa06272226f14f6a73a983c074ea07058f12. Only new worker files
are changed; main/max/PLAN/graph and all earlier notes remain untouched.
T9: no fixed-exponent I_d certificate, finite-degree promotion, or local
contact rigidity is assumed. Neither root nor mu_3 stratum of (Res_j) is
changed. The following proofs are independent of those parameters and
apply to every specialization satisfying their explicit hypotheses.
All THREE H5 families in the reviewed Theorem 7 remain in force.

## 1. Complete general-corner face hypotheses

Use x=u*t^rho, y=t^-h, p=rho-h-1>=0 and J_(u,t)(F,G)=-C*t^p,
C=h*kappa!=0. At a root alpha of M put delta=u-alpha. The complete pair
has polynomial delta coefficients, top rows M^m*t^(mW), M^n*t^(nW),
1<m<n coprime and E=ord_alpha M>=1. Carry the ACTUAL U1 record E_-;
a subtracted rational remainder is never assigned that record.

At this or a later joint common vertex let a,b be ANY coprime positive
normal and D=bW-aE>0. A source-contact exit has polynomial faces H,K of
weights mD,nD for wt(delta,t)=(-a,b), top t-degrees mW,nW, and

    (m+n)D=(p+1)b-a,       J_(delta,t)(H,K)=-C*t^p.        (1)

This comes from the ACTUAL full Jacobian, not sufficiency of a truncated
system. Positive-weight faces have only positive t-exponents, even when
the complete pair has negative endpoint rows.

## 2. The contact theorem, valid at every positive normal

**Theorem 1 (contact index).** Under (1),

    1<=D<=p,       gcd(D,b)=1,       b divides m or n.      (2)

Thus contacts are impossible for p=0 or gcd(W,E)>p. If b>=2, the two
least t-monomials have delta orders k,l and t-exponents i,j in exactly
one of these orientations:

    k=1,l=0: i+j=p+1, j=nD/b, b|n, a=bi-mD;
    k=0,l=1: i+j=p+1, i=mD/b, b|m, a=bj-nD.              (3)

Here i,j>=1. For every b, put Z=(p+1)E-W. Necessarily

    Z>0,       D|Z,       b Z=D((m+n)E-1).               (4)

*Proof.* Homogeneity implies that all delta exponents of H are k modulo
b, with nonnegative increases by multiples of b, and similarly for K
with l. If k+l>=2, the bracket is divisible by delta. If k=l=0 and
b>=2, every nonzero delta derivative has order at least b-1>=1, again
making the bracket divisible by delta. Neither can give (1). Thus for
b>=2, k+l=1. The lowest bracket coefficient is a nonzero multiple of
k*j-l*i (i,j>0), so i+j=p+1.

In orientation (1,0), the weight equations are bi-a=mD and bj=nD.
Reduction modulo b and gcd(a,b)=1 give gcd(mD,b)=1, hence gcd(D,b)=1
and b|n. Thus j=(n/b)D>=D and j<=p, proving D<=p. The other orientation
interchanges m,n and gives the second line of (3). Only the ACTUAL least
nonzero monomials were used; no generic row coefficient was assumed.

For b=1, (1) directly gives p=(m+n)D+a-1>=D; the gcd and divisibility
conditions are automatic. The orientation assertion is not made there.
This proves (2) for all positive normals, including slopes <=1.
Since gcd(W,E)|D, the asserted nonprimitive exclusion follows.
Eliminating a from D=bW-aE and (1) gives (4)'s equality. Its right side
is positive because E>=1 and m+n>=5. Hence Z>0; gcd(D,b)=1 gives D|Z.
QED.

**Corollary 1.1 (all corners with p=1).** Necessarily

    D=1, (a,b)=(n-m,n), nW-(n-m)E=1.                    (5)

Indeed b=1 would force p>=m+n. Otherwise i=j=1; the second orientation
would give b=m and a=m-n<0, while the first gives (5). This is at a
GENERAL vertex (W,E), not a redecision of the H5 shape.

**Corollary 1.2 (finite contact filter).** At fixed W,E,m,n,p, it suffices
to test D|Z with 1<=D<=p and b among the divisors of m or n, then
 a=(p+1)b-(m+n)D>0, gcd(a,b)=1, (4), and (3) when b>=2.
These are necessary conditions, not existence certificates.

U2: O1, negative modes are not deleted; positivity is proved only for the
exposed faces. O2, no digit valuation is used. O3, gcd(W,E) is retained,
and gcd(W,E)>p is a new nonprimitive contact exclusion. O4, the exact
local weight is used, not literal degree or an unconstructed adapter.

## 3. Toric boundary part of the contact theorem

**Corollary 1.3 (exact descent).** A contact (1) of an actually descended
H6 pair cannot occur at alpha=0, for any p or positive normal with D>0.

*Proof.* Here delta=u. A source monomial x^r*y^s becomes u^r*t^ell with
r,s>=0 and ell=rho*r-h*s. If ell>0, then r>=1. Every monomial of H,K
has positive ell, hence BOTH faces are divisible by u. Their bracket
has u exponent at least one and cannot supply -C*t^p. QED.

This concerns the actual toric boundary. Translating a nonzero root to
zero does not preserve this divisibility. U2 obstruction O4 is used
essentially through the full marked exponent map. All other faces and
E_- are retained; they can only further restrict the pair.

## 4. Entire sourced contact controls at arbitrary vertex sizes

For ALL d>=2,m>=2 put n=dm-1, a=n-m, q_d=1 and

    q_(j-1)=-q_j*(mj-1)/(m*(d-j+1)), j=d,...,1.

The complete polynomials

    H=delta^(dm)*t^((d-1)m)-delta*t,
    K=sum_(j=0)^d q_j*delta^(nj)*t^(1+a*j)                 (6)

have normalized top vertex (W,E)=(d-1,d) and J(H,K)=-q_0*t, q_0!=0.
For an all-parameter proof put X=delta^n*t^a; then H=delta*t*(X-1),
K=t*Q(X), Q=sum q_j X^j. Direct differentiation gives

    J(H,K)=t*((dm*X-1)Q-m*X*(X-1)Q').                    (7)

Its X^j coefficient for j>=1 is
m(d-j+1)q_(j-1)+(mj-1)q_j=0. Its constant is -q_0.
This proves the full physical identity, not just an angular identity.
These are NOT H6 marked solutions: K(0,t)=q_0*t violates source descent,
and the prescribed full M is not supplied. They show that regular local
coefficients plus the exact source cannot alone exclude a contact.

## First gap

Nonzero-root contacts surviving (2)--(4), and fractional strict-gap
resonances, must still be excluded using the SAME globally marked F,G
and actual E_-. Neither the index theorem nor toric divisibility proves
this. Toric divisibility cannot be imposed after recentering at alpha!=0.

## Controls and exact execution record

2224 exact checks PASS in 0.595s: 478 independently enumerated candidate
faces, 332 direct source monomial slots, and (6) at d=2..6,m=2..4.
Finite checks are regressions, not universal proofs. Initial P5 wording
was too strong: b=1 breaks the minimum-order orientation, NOT D<=p.
The corrected full-top control Z=delta*t^2+1,
H=t^2*(Z^2+1), K=t^3*(Z^3+3Z/2), has J=-3t^6 and both minimum delta
orders zero, with common normalized top vertex (3,1).

Scope audit: compositions fail C!=0; Abhyankar fails the constant angular
source; the n=5, (32,48), and extreme-row controls fail the exact source;
completion/finite-prefix controls fail full support/descent or a later
source row. These are hypothesis checks, not new runs of legacy checkers.
Effective noncoprime controls retain the gcd(m,n) hypothesis. K1/K2 retain
different actual E_-; negative cover rows remain. No algebraic root or
mu_3 value was selected. No independent review or repository-wide gate
is claimed.
