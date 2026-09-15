# R6-3 addendum 3: origin support, with exact scope

**Hypotheses and scope.** Characteristic zero, the complete corrected normalized
GGV equation (9),(11) of `h2ii-family-resj-astra-20260914.md`, q monic,
deg q=d, q'(0)=0, q(0)=c, A(0)=-c^2/4, A'(0)=b, and BOTH leading roots
and all zero strata retained. Set a=A''(0)/2, mu1=-ca/3, mu0=ba/3.
**AUTHOR PROOF** of the scope counterexamples in Sections 1-2.
The revised terminal claim is **OPEN for every d>=4**, not d>=3.
No fixed-exponent certificate is pursued. The previous miner note is unchanged.

Base: main c1ab9091f8c475370c70610e087d9d91adb25cec.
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

## First gap

No regular sequence of length d-1 in I_d, and no exclusion of all nonzero
coordinate strata for d>=4, has yet been constructed. The preceding R6
central-fibre proof applies only to b=c=0 and is not promoted to the full locus.

## Controls

The exact d=3 family is retained. Both leading roots and c=0 remain part of
the d>=4 claim. The hostile algebras in Section 2 test implication failures,
not the original system. Completion, finite-row, (32,48), extreme-row,
Abhyankar and automorphism controls retain their upstream scope in the
reviewed dictionary and r53 review; no chart applicability is changed here.
