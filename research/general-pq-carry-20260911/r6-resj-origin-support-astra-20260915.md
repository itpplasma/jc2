# R6-3 addendum 3: origin support, with exact scope

**Hypotheses and scope.** Characteristic zero, the complete corrected normalized
GGV equation (9),(11) of `h2ii-family-resj-astra-20260914.md`, q monic,
deg q=d, q'(0)=0, q(0)=c, A(0)=-c^2/4, A'(0)=b, and BOTH leading roots
and all zero strata retained. Set a=A''(0)/2, mu1=-ca/3, mu0=ba/3.
**AUTHOR PROOF** of the scope counterexamples in Sections 1-2 and the
all-d face exclusions in Section 3 and counting-growth theorem in Section 5.
Section 4 identifies a finite Hilbert fingerprint, not a uniform Hilbert theorem.
The revised terminal claim is **OPEN uniformly in d>=4**, not d>=3.
No fixed-exponent certificate is pursued. The previous miner note is unchanged.

T9 audited at main c1ab9091f8c475370c70610e087d9d91adb25cec.
Sections 3-6 reconciled with main 6d1a23a081449caad0a523448b92ff92093a4dcf.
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
      exact integer counts and hostile algebras; no rational Groebner bases.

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

## 4. The complete Hilbert-function fingerprint and its first unproved use

Put

    F_d(t)=product_(e=2d)^(4d-4)(1-t^e)
              /((1-t^d)*product_(r=1)^(d-2)(1-t^r)).       (7)

Let [F_d]_+ retain coefficients strictly before the FIRST nonpositive
coefficient and set that and all later coefficients to zero.
**Finite exact observation:** all coefficients of [F_d]_+ agree with all
four MODULAR Hilbert-function lists printed in T9, at d=4,5,6,7.
This is stronger than matching just colength and last nonzero weight. Two
integer implementations (parts DP and independent numerator/denominator
series division) verify the identity against the literal T9 arrays.
It does NOT prove the arrays equal the characteristic-zero Hilbert functions.

The product (7) has an exact structural meaning for every d: it is the
Euler series of the Koszul complex on the 2d-3 homogeneous residual rows.
In each weight the complex is finite-dimensional, so alternating dimensions
of its chain spaces equal alternating dimensions of its homology. Therefore

    Hilb(B_d)=F_d+sum_(i>=1)(-1)^(i+1)Hilb(H_i(Koszul)).    (8)

This is a degreewise identity of formal series, not an exactness assertion.
To justify replacing Hilb(B_d) by [F_d]_+ needs a proof about the actual
Koszul homology or the residual multiplication maps; (Piv_j) does not
supply one. Neither the finite match nor generic-system terminology is
used as that proof. In particular no regular sequence has been extracted.

Controller predictions, frozen before reading any d=8 or d=9 Hilbert output:

    d=8: [F_8]_+ has top weight 49, total 43133, HF(49)=468.
         The untruncated coefficient at weight 50 is -8.
    d=9: [F_9]_+ has top weight 61, total 215702, HF(61)=1228.
         The untruncated coefficient at weight 62 is -844.

These are exact arithmetic properties of (7) and predictions ONLY for I_d.
The exact controller system requested is the already-delivered complete
I_8 (or companion module (13)), both roots, at weights 50..57. If those
components all span, positive weights <=8 imply that every weight >=50
spans, proving origin-support at d=8 and b^4 membership at weight 60.
No such rank computation was run here. A differing d=8 Hilbert function
would refute the fingerprint, NOT the origin-support conjecture.

## 5. Rigorous growth of the counting obstruction, without a socle heuristic

Let P_d(n) count partitions with parts <=d-2, zero at negative integers.
Define rows_d(n)=P_d(n)+P_d(n-d) and
cols_d(n)=sum_(e=2d+1)^(4d-4)(P_d(n-e)+P_d(n-d-e)), exactly as T9.
These depend only on the grading, not a prime or choice of root.

**Theorem 4 (AUTHOR PROOF).** For each fixed real 0<kappa<pi^2/24,

    g(d)>=floor(kappa*d^2/(log d)^2)                      (9)

for all sufficiently large integer d. In particular g(d)/(2d-1) tends to
infinity. For every fixed integer N>=1 the component of weight N(2d-1)
is also NOT fully spanned for all sufficiently large d. This is a theorem
about the entire component, NOT nonmembership of the particular b^N.

Proof. Denote the unrestricted partition count by p(n). Removing one part
j>=d-1 gives, by a union bound and monotonicity of p,

    0<=p(n)-P_d(n)<=sum_(j=d-1)^n p(n-j)<=n*p(n-d+1).

Every one of the 4d-8 summands in cols_d(n) is <=p(n-2d-1). Consequently

    rows_d(n)-cols_d(n)
      >=p(n)-n*p(n-d+1)-(4d-8)*p(n-2d-1).                (10)

The only external analytic input is the Hardy--Ramanujan formula
p(n)~exp(C*sqrt(n))/(4*sqrt(3)*n), C=pi*sqrt(2/3), quoted from NIST DLMF
27.14.8 (https://dlmf.nist.gov/27.14.E8, accessed 15 September 2026).
For n=floor(kappa*d^2/(log d)^2) and L=d-1 or 2d+1 it gives

    p(n-L)/p(n)=(1+o(1))*n/(n-L)
                    *exp(-C*L/(sqrt(n)+sqrt(n-L))).      (11)

Here n-L tends to infinity; L/n tends to zero. Rationalizing the square
roots gives sqrt(n)-sqrt(n-L)=L/(2sqrt(n))+O(L^2/n^(3/2)); the
error is O((log d)^3/d)=o(1). Thus the two ratios in (11) are respectively

    d^(-C/(2*sqrt(kappa)))*(1+o(1)),
    d^(-C/sqrt(kappa))*(1+o(1)).

The exponent C/(2*sqrt(kappa)) is >2 by the stated bound on kappa.
Thus n times the first ratio and (4d-8) times the second both tend to zero.
The right side of (10) is p(n)*(1-o(1))>0, proving (9).
For each fixed d>=4 the maximum defining g(d) is finite: partial fractions
of product_(r=1)^(d-2)(1-t^r)^(-1) give
P_d(n)~n^(d-3)/((d-3)!*(d-2)!). Only the pole at t=1 has order d-2
(the factor of weight 1 excludes every other root from that order).
Thus cols_d/rows_d tends to 2d-4>1. This also justifies using a maximum.

For the final assertion take n=N(2d-1) directly in (10), rather than
assuming positivity at every weight below g. For N>=2, n/(n-L) is bounded
and sqrt(n)-sqrt(n-L) is bounded below by a positive multiple of sqrt(d)
for L=d-1,2d+1. Both error ratios are O(exp(-c_N*sqrt(d))); their polynomial
prefactors vanish in the limit. For N=1 the column bound is zero because
n-2d-1=-2, and rows_d(n)>0. Hence rows_d(n)>cols_d(n) as claimed. QED

Choosing kappa=1/4 is already valid. Formula (9) also implies the weaker
bound g(d)>=floor(d^(2-epsilon)) for every fixed 0<epsilon<1 and all
sufficiently large d. It respects s(d)>=g(d) whenever B_d is Artinian.
It gives no upper bound on s(d), no primaryness theorem, no minimal
b-exponent, and no claimed finite threshold for the asymptotic regime.
The checker tests the exact partition inequalities against Euler's independent
pentagonal recurrence and finite positive-count regressions; (11), not
those regressions, is the all-degree justification.

## 6. Exploratory control and reproducibility

A higher-degree descendant of (1) was explicitly tested, not assumed absent:
with d=12, c=1, b=a=0, put T=y^3,
q=T^4+u*T^3+v*T^2+w*T+1 and
A=lambda*T^8+sum_(i=1)^7 a_i*T^i-1/4, lambda=-1/12 or 1/20.
Use the ORIGINAL equation with y*d/dy=3T*d/dT and solve its high
coefficients. The remaining seven equations in u,v,w gave unit ideals
modulo 30071 at both roots (8.9 s and 8.6 s; inputs below 1 MB).
These are MODULAR exploratory results ONLY, not a characteristic-zero
exclusion and not an origin-support proof. The optional --d12-probe checker
regenerates the exact systems and runs only these two modular bases under
one 50-second alarm. No rational Groebner basis was computed.
Default replay: 137 PASS in 1.121 s; with both optional probes: 139 PASS
in 18.633 s. All executed predictions matched; the d=8,9 predictions
remain untested here. These checks do not promote the all-d target.

## First gap

No regular sequence of length d-1 in I_d, and no exclusion of all nonzero
coordinate strata for d>=4, has yet been constructed. The preceding R6
central-fibre proof applies only to b=c=0. Section 3 uses it only where
the support monoid forces that hypothesis; resonant and c-tied maximal
supports, in particular the full grading face, remain unexcluded. The
Koszul-homology contribution in (8) is uncontrolled uniformly in d;
the finite fingerprint and the lower bound (9) do not eliminate it.

## Controls

The exact d=3 family is retained. Both leading roots and c=0 remain part of
the d>=4 claim. The hostile algebras in Section 2 test implication failures,
not the original system. Completion, finite-row, (32,48), extreme-row,
Abhyankar and automorphism controls retain their upstream scope in the
reviewed dictionary and r53 review; no chart applicability is changed here.
