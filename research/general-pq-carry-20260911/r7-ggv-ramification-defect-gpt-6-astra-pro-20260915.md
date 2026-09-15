# R7 global invariant II: residual ramification divisor and cancellation split

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
This continues the odd critical-map checkpoint. It gives an exact global
classification of the cancellations left by the divisor count in the m=0
mixed sector. It recovers the earlier R6 numerical degree bound but strengthens
its interpretation to an effective residual divisor and two explicit algebraic
consumer conditions. Arbitrary mixed-sector emptiness remains **OPEN**.

```text
TERMINAL CLAIM: exclude every c=0,b!=0 mixed normalized solution.
ESTABLISHED: Z=D(x^2)/(2xN(x^2)) is odd degree 2ell and
  J_T(x^2)=-Z'/[2(Z+x)^2]; reviewed R6 gives exact J_T orders at every
  noncontact in a full m=0 solution and reviewed R5 gives the exact source
  order ord_0 T=2k-2.
NEW: Ram(Z) splits canonically into a marked part plus pi^*(div G), with
  deg G=Delta. The full residual forces the repeated-N part of G into q'
  and the finite-critical part into one explicit polynomial K_T.
FIRST GAP: prove these two divisibilities incompatible with b!=0 for arbitrary
  Delta, or reduce them uniformly to finite colength.
FALSIFIER: a marked ramification order different from the theorem, a residual
  root at yq=0, or failure of the Wronskian/Q_J identity.
FORBIDDEN: count affine zeros of Z' at ramified poles; call the recovered R6
  inequality a new exclusion; assume G=1; assume N squarefree.
CHECK: check_r7_ggv_ramification_defect.py; symbolic Wronskian/full-residual
  identities, local order oracles and degree arithmetic.
```

## 1. Full m=0 hypotheses and notation

Assume a FULL normalized scalar solution over C with c=0,b!=0,m=0,d>=3.
Write

    q=y^k H J,  k>=2,

where H contains all nonzero contact roots with full q multiplicities and J
all noncontacts with full multiplicities. Let

    h=deg H, j=deg J, u=deg rad(J),
    S=squarefree simple-A subfactor of J, s=deg S.

The reviewed pole classification gives the reduced denominator

    P=H^2 S, ell=deg P=2h+s,
    T=N/P, D=P-2yN.                                      (1)

At a contact alpha of q multiplicity e, T has pole order 2e. At a simple-A
noncontact of q multiplicity f, T has a simple pole of residue one. At a
regular noncontact T is regular. At the marked origin

    ord_0 T=2k-2                                           (2)

with nonzero leading coefficient. The R6 full-residual theorem gives, at a
regular noncontact beta of multiplicity f,

    ord_beta J_T=2f-1,                                    (3a)

and at a simple-A noncontact

    ord_beta J_T=2f-3.                                    (3b)

These are exact orders, not lower bounds. All roots may be complex and all
multiplicities are retained.

Let pi:P1_x->P1_y be y=x^2 and let Z be the preceding odd critical map.

## 2. Exact marked ramification

**Lemma 1.** The ramification divisor of Z has the following exact marked
contributions.

1. At x=0 the ramification order is 4k-4.
2. Every lift of a contact is unramified.
3. If beta is ANY noncontact of q multiplicity f, then each of its two lifts
   has ramification order exactly 2f-1.
4. Infinity is unramified.

Proof. From (2), T(x^2) has zero order 4k-4, hence
Z+x=1/[2xT(x^2)] has a pole of order 4k-3 at zero. Thus Z has local degree
4k-3 and ramification 4k-4.

At a contact, Z+x has a zero of order 2e, so
Z=-x+O((x-x0)^(2e)); its derivative is -1.

At a simple-A noncontact, Z+x has a simple zero. Equation
J_T(x^2)=-Z'/[2(Z+x)^2] and (3b) therefore give
ord_x0 Z'=2f-1.

At a regular noncontact, if T(beta)!=0 then Z+x is a unit and (3a) gives
ord Z'=2f-1. If T has a zero of order g>=1, then Z has a pole of order g;
for a pole of local degree g the right side of the critical identity has
order g-1. Comparing with (3a) gives g=2f, hence again ramification 2f-1.
The infinity assertion is the previous theorem's linear asymptotic. QED.

No case assumes a regular noncontact value of T is nonzero; the zero stratum
is explicitly retained.

## 3. The residual branch divisor

Since deg Z=2ell, Riemann-Hurwitz gives deg Ram(Z)=4ell-2. Define the marked
effective divisor

 R_mark=(4k-4)[0]
        +sum_(beta noncontact) sum_(x^2=beta)(2f_beta-1)[x]. (4)

By Lemma 1 its coefficients are EXACT coefficients of Ram(Z), so

    R_free=Ram(Z)-R_mark                                  (5)

is effective, not merely a virtual divisor. Its support is disjoint from
x=0,infinity and every lift of a q-root. Because Z is odd, R_free is invariant
under x->-x. Since pi is unramified on its support, there is therefore a
unique effective divisor B_free on the y-line such that

    R_free=pi^* B_free.                                   (6)

Its degree is

 Delta=deg B_free
      =2ell-2k-2j+u+1
      =6h+2s-2d+u+1 >=0.                                 (7)

Thus the older R6 bound

    2d <= 6h+2s+u+1                                      (8)

is precisely the nonnegativity of a residual ramification degree. Equation
(8) is NOT claimed as new; (5)--(7) classify exactly what its slack means.
Equality in (8) means Z has no unmarked ramification anywhere on P1.

## 4. Wronskian factorization: the divisor is one polynomial

Write Z=A_Z/B_Z with

    A_Z=D(x^2), B_Z=2xN(x^2).

They are coprime. The finite ramification polynomial is the Wronskian
A_Z'B_Z-A_ZB_Z'. Direct differentiation gives the global identity

 A_Z'B_Z-A_ZB_Z'=-2 Q_J(x^2),                             (9)
 Q_J=2y(N'P-NP')+NP+2yN^2.                              (10)

Its degree is 4ell-2, with no missing ramification at infinity. Lemma 1 is
therefore equivalent to a unique MONIC polynomial G in C[y] satisfying

 Q_J=theta(2theta-1) y^(2k-2) [J^2/rad(J)] G,             (11)
 deg G=Delta,   gcd(G,yHJ)=1.                              (12)

Every root gamma of G, with multiplicity r, gives the pair of unmarked
ramification points x^2=gamma, each of ramification order r. Conversely every
unmarked ramification is obtained this way. Repeated roots of G are retained.

Identity (9) also explains why Q_J is the denominator of the preceding
beta_T invariant: beta_T=-Xi/(4yP Q_J). The residual of the full connection
is forced to cancel the ENTIRE critical divisor of Z, not an arbitrary list
of local moments.

For comparison with R6, its polynomial called W is exactly Q_J. Its proved
divisibility is algebraically equivalent to (11) without naming G. The new
content here is the exact ramification interpretation, the residual effective
divisor, and the consumer split below; no prior theorem is relabelled as new.

## 5. Full-residual split of the unmarked divisor

The exact m=0 full equation has a particularly simple x-form. Put
q_x=d(q(x^2))/dx and view A=A(x^2). Then

 4 A x Z' = q K_x,
 K_x=2(Z+x)^2 q_x+q(Z-2x).                               (13)

Indeed direct substitution into
F_T=A'-6yT^2A-b(1+3yT)=0 gives

 F_T= -[4AxZ'-qK_x]/[8Zx(Z+x)].                          (14)

After replacing Z by P,N, one has

 K_x=K_T(x^2)/(2x N(x^2)^2),                             (15)
 K_T=2P^2 q' + q N(P-6yN).                              (16)

Now split the monic residual polynomial

    G_pole=gcd(G,N), G_fin=G/G_pole.                     (17)

**Theorem 2 (cancellation classification).** Every full m=0 solution satisfies

    G_pole | gcd(N,N',q'),
    G_fin  | K_T.                                        (18)

Proof. Let gamma be a root of G.

If N(gamma)!=0, the lifts of gamma are finite ramification points of Z and
q(gamma)!=0 by (12). If gamma has multiplicity r in G then Z' has zero order
r at either lift. Equation (13), with A polynomial and q a unit, shows K_x
has zero order at least r. Its denominator in (15) is a unit, hence K_T has
order at least r at gamma. This proves the second divisibility after removing
the N-supported part.

If N(gamma)=0 with multiplicity g, reducedness gives P(gamma)D(gamma)!=0.
Then Z has a pole of local degree g, so its ramification order is g-1 and
(11) gives ord_gamma G=g-1. Because gamma is not a q-root, q is a unit.
The full equation at T=0 gives A'=b. Differentiating
q^2+4by=4A(1-2yT) shows q' has order at least g-1: if A(gamma)!=0 the
leading term is 4A R' and the order is exactly g-1; if A(gamma)=0 then
A has a simple zero (A'=b!=0) and the order can only increase. Therefore
(y-gamma)^(g-1) divides q'. It also divides both N and N'. This proves the
first divisibility including every repeated-zero stratum. QED.

A useful squarefree special case is immediate:

    N squarefree  ==>  G_pole=1 and G | K_T.             (19)

No generic squarefreeness assumption is made in the theorem.

## 6. What is now reduced, and what is not

Equations (11),(12),(18) give a root-free replacement for arbitrary
configuration casework. Every surviving full m=0 profile must provide ONE
monic polynomial G of the fixed degree Delta such that simultaneously

* Q_J has the exact factorization (11);
* G avoids yq;
* its repeated-N component divides q';
* its complementary component divides K_T.

The variables q,m,A,b themselves can additionally be eliminated by the
preceding T-only reconstruction theorem. This is a finite-colength/H10-suitable
consumer: G is not a freely moving set of roots but the quotient of the
critical polynomial Q_J by the forced divisor.

The result does NOT prove G=1, and G=1 would still not by itself prove
emptiness. The existing two-location exclusion is therefore not claimed to
follow from Riemann-Hurwitz alone. Its stronger source/contact identities
remain necessary. This is the precise point at which the requested global
sector-exclusion theorem currently fails.

The large-degree CRT hostile families are not counterexamples to (11): the
proof consumes the exact full-residual J_T orders. Those controls fail the
full system, and the preceding u_1 invariant detects that failure before this
ramification theorem is invoked.

## Verification and first gap

The checker independently proves (9),(14)--(16), checks the leading degree of
Q_J and the parity/degree formula for broad integer profiles, and replays local
finite-critical and ramified-pole orders. Finite loops are regressions, not the
proof of universal divisibility. No Groebner basis, independent review or
repository-wide gate is claimed.

**First gap:** exclude a nonconstant G satisfying (11),(18), and then decide
the saturated case G=1, uniformly in d. The natural next attacks are the
squarefree-N branch G|K_T, the repeated-N branch G_pole|q', and the
Delta=0 equality stratum. Until those are closed, arbitrary mixed-sector
emptiness and B16 remain OPEN.
