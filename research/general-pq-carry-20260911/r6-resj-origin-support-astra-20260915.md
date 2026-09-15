# R6-3 addendum 3: origin support, with exact scope

**Hypotheses and scope.** Characteristic zero, the complete corrected normalized
GGV equation (9),(11) of `h2ii-family-resj-astra-20260914.md`, q monic,
deg q=d, q'(0)=0, q(0)=c, A(0)=-c^2/4, A'(0)=b, and BOTH leading roots
and all zero strata retained. Set a=A''(0)/2, mu1=-ca/3, mu0=ba/3.
**AUTHOR PROOF** of the scope counterexamples in Sections 1-2 and the
all-d face exclusions in Section 3.
The revised terminal claim is **OPEN uniformly in d>=4**, not d>=3.
No fixed-exponent certificate is pursued. The previous miner note is unchanged.

T9 audited at main c1ab9091f8c475370c70610e087d9d91adb25cec.
Section 3 reconciled with main 97193c23f83783e4d8905b27a8456b67fd128b71.
Branch: worker/r6-resj-miner-astra-20260915.

    TERMINAL CLAIM: radical(I_d)=(q1,...,q_(d-2),c) for all d>=4,
      componentwise in the complete leading-root algebra.
    ESTABLISHED: R5 Sections 1-3,8 and its r53 review; T9 as read at the
      base above; preceding R6 Lemmas 1-2 (AUTHOR PROOF, not reviewed).
    FIRST GAP: excluding a point with (b,c)!=(0,0) uniformly in d.
    FALSIFIER: an exact nontrivial normalized solution at any d>=4.
    FORBIDDEN: promote modular nonmembership; infer b's nilpotence index
      from the Hilbert function; discard coordinate-zero strata;
      use descending construction pivots as residual regularity pivots.
    CHECK: check_r6_resj_origin_support.py; original equation oracle,
      exact integer counts and hostile algebras; no Groebner bases.

## 1. The d=3 exception and the exact content of T9

**Lemma 1 (AUTHOR PROOF).** The stronger origin-only assertion is FALSE
at d=3. For every c in C the polynomials

    q=y^3+c,  A=-q^2/4,  b=mu1=mu0=0                     (1)

satisfy all five normalized initial conditions and the complete equation.
They lie at leading root lambda=-1/4, one of the two roots of
144 lambda^2+24 lambda-3. For c!=0 this is a nontrivial residual point.
This does not refute (C_3), since b=0.

Proof. The initial conditions follow by differentiating (1). Substituting
A=-q^2/4 and b=mu1=mu0=0 into the ORIGINAL equation, its left-minus-right
side is exactly

    (q^3/2)*(3(q-c)-y*q'),

which vanishes for q=y^3+c. No subset of rows was substituted. QED

At the stated main revision T9 explicitly labels b^3 nonmembership at d=7
MODULAR; its exact characteristic-zero kernel certificate is still a cluster
job. What is exact there is b^4 membership and V(I_7)={0}. Thus this note
neither uses b^3 membership nor promotes its modular nonmembership. If the
kernel certificate is subsequently committed, that qualification can be removed.

T9's proven all-d inequality is s(d)>=g(d), NOT equality. Its actual table is

    d:        4   5   6   7
    g(d):    14  21  29  38
    s(d):    14  21  30  39   (last equality modular; upper bound exact).

The displayed mod-p Hilbert functions sum to 66,338,1709,8621. They obey
the module-count lower bound at every displayed weight. The checker replays
these arithmetic facts; it does not rerun the controller's large systems.

## 2. Three distinctions needed for the new target

(a) A growing socle is NOT an obstruction to a fixed power of one chosen
homogeneous element being zero. For example

    D_M=K[x,z]/(x^2,z^M),  wt(x)=p, wt(z)=1, b=x

has top weight p+M-1, but b^2=0 for every M. This is a hostile algebra,
NOT a GGV solution. Consequently T9's conjecture C2 cannot be used as a
proved bridge from the counting bound to unbounded minimal b-exponent.
The fixed-exponent search is dropped as requested, not declared impossible
by an inference that the source itself explicitly labels conjectural.

(b) No finite set of modular nonmembership tests alone proves rational
nonmembership: take I=(P*x) over Z with P the product of those primes.
Then x belongs to I over Q, but not modulo any of those primes. T9's exact
left-kernel witness is the appropriate missing certificate.

(c) Existence of a regular sequence of length n INSIDE the ideal is not
in general equivalent to finding n of its supplied generators. The ideal

    (xz, x(x-z), z(x-z))=(x^2,xz,z^2) in K[x,z]

is origin-primary, but every pair of the three displayed generators shares
a nonconstant factor, so no such pair is regular. Linear combinations give
x^2,z^2. Thus a proof using combinations of residual rows is allowed, but
calling a literal subset of them automatic would be false.

## 3. Uniform tropical-face exclusions, not just the grading weight

Write z=(q1,...,q_(d-2),c), w=(1,...,d-2,d), p=2d-1. For a real
weight vector nu, use the MAXIMUM-weight initial form and set

    M=max_i(nu_i/w_i),  S={i:nu_i/w_i=M}.                    (2)

Let pi_S set all coordinates outside S to zero. If a w-homogeneous
polynomial f of weight e has pi_S(f)!=0, then

    in_nu(f)=pi_S(f).                                      (3)

Indeed a monomial supported in S has nu-weight M*e, while every monomial
using a variable outside S has strictly smaller nu-weight. This proves (3)
for arbitrary real nu, including ties and negative weights.

**Theorem 2 (AUTHOR PROOF, every d>=4, both roots).** The initial forms
of the COMPLETE residual rows have no common zero in the coordinate torus
in either of the following regions:

  (i) S consists of c alone;
  (ii) c is not in S and p is NOT in the additive monoid generated by the
       integer weights of the q_r in S.

The same assertions hold after restricting first to ANY coordinate stratum
J: take S as the maximal-ratio subset of J. Thus c=0 and zero q coefficients
are not discarded. For minimum-weight initials replace nu by -nu.

Proof of (i). R_(2d) has c^2 coefficient eta_d, a scalar unit at both roots
(R5 Section 8; r53 item 9). Here is its complete algebraic witness:

    k=6-8d,  k*lambda^2-3lambda+3/8=0,
    g=((16d-12)lambda-1)/(4(3d-4)),
    eta_d=(6-4d)g^2+(2d-3)lambda+3/4-3g,
    Norm(eta_d)=-(d-3)(27d^3-64d^2+48d-9)
                    /(4(3d-4)^2(4d-3)).                   (4)

The c-axis specialization q=y^d+c, A=lambda*y^(2d)+g*c*y^d-c^2/4
in the original squares gives g from the c*y^(3d) coefficient and eta_d
from c^2*y^(2d). Multiplying the two conjugates gives (4). For d>=4,
27d^3-64d^2+48d-9=d^2(27d-64)+48d-9>0. Hence no root factor is lost.
Equation (3) makes in_nu(R_(2d))=eta_d*c^2, which cannot vanish on the
c-nonzero torus. The d=3 failure in (4) agrees with (1).

Proof of (ii). The constructed b is homogeneous of weight p. After pi_S,
no monomial of that weight exists, so b restricts IDENTICALLY to zero;
also c=0. At a zero of all restricted residuals, exact reconstruction
therefore gives a polynomial solution with b=c=0. The ORIGINAL equation is

    (3/8)(q^2-4A)^2=4y*A*A'.                               (5)

If A has a nonzero root alpha of multiplicity m, the right side has odd
order 2m-1 there, with nonzero leading coefficient 4*alpha*m*V(alpha)^2
when A=(y-alpha)^m V. The left side is a square. Thus A has no nonzero
root. Degree comparison gives deg A=2d, so A=lambda*y^(2d), and (5)
forces q=y^d by monicity. Therefore the restricted residual locus is the
origin. A torus point has all S-coordinates nonzero and cannot be such a
point. Some restricted row is nonzero there; (3) says its initial form is
that same restriction. This excludes a common zero of all initial rows.
All steps work on both factors when the leading-root algebra splits. QED

**Corollary 3 (AUTHOR PROOF, every d>=4).** Every unique-q_r maximum
with r NOT dividing 2d-1 is excluded. More generally a maximal support
whose weights have a gcd not dividing 2d-1 is excluded. For a single such
axis the restricted ideal contains

    q_r^floor((4d-4)/r).                                   (6)

Proof. In one variable each nonzero restricted row of weight e is a scalar
times q_r^(e/r). Theorem 2 proves that at least one is nonzero, and every
residual weight is at most 4d-4. Multiply that row by the required power of
q_r and divide by its nonzero scalar. At a split root algebra do this in
each field factor, using their idempotents to retain BOTH factors. There
is no division by q_r or a free-parameter minor. QED

These statements do NOT cover all weights. A weight-one maximum is resonant
(p is a sum of ones); a tied set containing c and some q_r is not case (i);
and the grading vector w has every variable tied and is not covered.
No assertion that these remaining regions are empty is made. This is a
proved exclusion of actual regions, not an extrapolation from sample weights.

Independent checker: the original squares reproduce (4) symbolically in d;
source-free coefficient solves check all coefficients, both roots, and
nonzero residual witnesses on nonresonant axes at d=4,5,7,12,27. These are
regressions for the proof, not its universal justification.

## First gap

No regular sequence of length d-1 in I_d, and no exclusion of all nonzero
coordinate strata for d>=4, has yet been constructed. The preceding R6
central-fibre proof applies only to b=c=0. Section 3 uses it only where
the support monoid forces that hypothesis; resonant and c-tied maximal
supports, in particular the full grading face, remain unexcluded.

## Controls

The exact d=3 family is retained. Both leading roots and c=0 remain part of
the d>=4 claim. The hostile algebras in Section 2 test implication failures,
not the original system. Completion, finite-row, (32,48), extreme-row,
Abhyankar and automorphism controls retain their upstream scope in the
reviewed dictionary and r53 review; no chart applicability is changed here.
