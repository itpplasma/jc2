# Independent Astra audit of the polynomial coboundary obstruction

22 September 2026. Reviewer: independent Astra Max, `a1_exact_integrality_max`.
Verdict: **PASS WITH SCOPE**. This is a separate audit of the new lemma;
the original collision-control verdict in `review.md` remains unchanged.
No authoritative state is promoted here.

## Frozen packet

Author base:

    4bf6992e6c5577dfd34301ce336bffeda775a045

The continuation `polynomial-coboundary.md` was independently rehashed:

    file SHA-256:
    dbce68b1427948421626116172d1156f40e5a8f9942ac57241bd7b3b158da3ec

    git diff --no-index /dev/null patch SHA-256:
    d30f371317dfa112bd2a225c2d769b62b1011f79e40dd678db8b12f3c5fe25cd

The shared checkout was `f43084fb6918dff2ad4623461d145d5da48d1c9d` at
the final verification. The continuation and its original control
dependencies were unchanged. I read the complete continuation and used
the already loaded proof-audit protocol. No external theorem is needed
for its local algebra or parity argument.

## The local lemma survives arbitrary cancellation

Let the degree in `Z` be `m`, and use the complete formal regular
coefficient ring `C[[s]]`, as the author does. Put

    r=min_j(ord(k_j)-2j).

This minimum is finite. Substitution `Z=T/s^2` produces a nonzero
initial polynomial `K0(T)`; distinct powers of `T` cannot cancel its
definition. A term contributing to that polynomial has

    ord(k_j)=r+2j>=0.

Thus, when `r<0`, `K0` vanishes to order at least
`k=ceil(-r/2)` at `T=0`.

The reflected expression has initial polynomial
`(-1)^r K0(a-T)`. This sign is exact: all contributing coefficient
orders differ from `r` by even integers. The even regular tail of
`C(s)=a/s^2+O(1)` only contributes at larger orders. It cannot change
this initial comparison.

If `r<-m`, then `m>=1` and `r<=-2`. The scalar coboundary of pole
order at most one contributes nothing there, so

    K0(T)=(-1)^r K0(a-T).

This gives a second zero of multiplicity at least `k`, at `T=a`.
Since `a!=0`, the two zeros are distinct, and hence

    deg K0 >= 2k >= -r > m.

That contradicts `deg K0<=m`. Therefore `r>=-m`, and the highest
coefficient satisfies `ord(k_m)>=m`. Degree zero is immediate from
regularity. The proof uses the complete leading polynomial, not a
dominant individual monomial; cancellation between its powers is
fully retained.

An unbounded family gives a particularly strong calibration. Allow an
even regular tail and put

    C=a/s^2+2+5s^2,
    I=s^2 Z^2-s^2 C Z,
    L=sZ.

Then `tau(I)=I` and `L-tau(L)=sC`. Consequently, for every `N>=1`,

    K_N=L+I^N,
    K_N-tau(K_N)=sC=a/s+2s+5s^3.

All coefficients of `K_N` are regular; its degree is `2N` and its top
coefficient is `s^(2N)`. Its weighted initial polynomial is
`[T(T-a)]^N`. Thus arbitrarily high-degree cancellations attain the
claimed bound exactly. A proposed bound twice as large would fail on
this same family. This all-`N` statement follows from the two algebraic
identities for `I,L`, not from the finite replay.

The nonzero double pole is essential. If the reflection coefficient
is replaced by the regular constant `a`, the invariant `Z^2-aZ` has
top valuation zero. The oracle deliberately accepts this as a
counterexample to the lemma with its double-pole hypothesis removed.

## Global source polynomiality and parity

For a polynomial candidate of positive `Y` degree `m`, comparison of
the highest coefficient gives exactly

    f_m(u)=(-1)^m u^(2m) f_m(1/u).

There is no other term of degree `m` in `Y` that could cancel a
negative power of `u` in this equation. It therefore forces
`deg f_m<=2m`.

Both finite divisors `u=1` and `u=-1` are genuine divisors of the
original polynomial source. On each, `s=u-u^-1` has derivative two,
so it is a valid local parameter; the chosen branch of
`t=u+u^-1` is even, with constant term `2` or `-2`. The exact formulas

    Z=uY,  tau(Z)=t h-Z,
    h=s^2+2+s^-2,  G=s^3/3+2s-s^-1

give the local lemma its required nonzero double pole and scalar
simple pole on each branch. The transformed coefficient of `Z^m` is
`f_m(u(s))/u(s)^m`; the denominator is a unit. Hence `f_m` vanishes
to order at least `m` at each of `1,-1`.

Combining these two lower bounds with its degree upper bound gives

    f_m(u)=c(u^2-1)^m,  c!=0.

In particular, the conclusion that this coefficient is even is valid
for every `m`, without a bound on the degrees of lower coefficients.

The polynomial involution `rho(u,Y)=(-u,Y)` commutes with the rational
involution `tau`, and `rho(G)=-G`. Projecting any supposed solution
onto its `rho`-odd part therefore preserves its coboundary `G`.
If that odd part has positive `Y` degree, its leading coefficient
would be both odd and of the nonzero even form above. If its `Y`
degree is zero, its coboundary has no pole at `u=1,-1`, whereas `G`
has residue `-1/2` at each. Both cases are impossible.

This proves nonexistence in the entire polynomial ring `C[u,Y]`,
not merely in a bounded ansatz. Since `X=u+Y^2` is a polynomial
coordinate change, it is exactly the original source ring `C[X,Y]`.
Opposite signs and nonzero scalings follow by rescaling the proposed
polynomial. For equality of differentials, the difference is constant
on the connected `U`; anti-invariance makes that constant zero.

## Source applicability and an independent check of its consequence

For a polynomial Keller pair invariant on every pair of `D`, the form

    kappa(-Y du)-P dQ

is a closed polynomial one-form on the whole source plane. Polynomial
integration in characteristic zero supplies its polynomial primitive
`H`. Since `P,Q` agree under `tau`, pulling back and subtracting gives

    d(tau(H)-H)=kappa dG.

This is precisely an excluded nonzero multiple of the polynomial
coboundary problem. It needs only that all pairs in `D` are collisions;
it does not need equality with the entire fibre-product relation.
The signs and the source-to-relation map are correct.

There is also a direct independent check of this nonrealizability
consequence, using the same reviewed local lemma. If a polynomial `F`
is `tau`-invariant, its `rho`-odd part is likewise invariant. Applied
to scalar coboundary zero, the top-coefficient argument excludes any
positive `Y` degree for that odd part. In degree zero, a polynomial
`f(u)=f(1/u)` is constant, and an odd constant is zero. Thus every
polynomial `tau`-invariant is even in `u`. Any two such polynomials
have Jacobian divisible by `u`, so cannot have nonzero constant
Jacobian. This checks the source exclusion without appealing to a
quotient target or assuming finiteness of its projections.

The de Rham class statement is correctly a vector-space quotient:
`H -> H-tau(H)` is linear on the original source ring and takes values
in the anti-invariant part of `O(U)`. It is not an ideal or module
quotient. The rational solution `H=G/2` exists in `O(U)` and fails
exactly the whole-plane polynomiality requirement.

## Exact evidence and boundaries

The independent program `polynomial_coboundary_oracle.py` imports no
author code. It checks the two local reflection identities, the
all-`N` cancellation identity, full degree-2, degree-8 and degree-34
replays with the even regular tail, and both actual finite-divisor
coordinate changes. It also checks all coefficient vectors in the
78 forbidden leading-polynomial spaces for `1<=m<=12`, using exact
matrix ranks after the lawful normalization `a=1`. These finite
rank checks calibrate the initial-polynomial argument; the proof
above supplies its unbounded quantifier.

In a separate global mutation, deleting the two finite poles replaces
`G` by

    G0=(u^3-u^-3)/3+u-u^-1.

The polynomial `H0=u^3/3+u` then satisfies
`H0-tau(H0)=G0`, and `dG0` is still the corresponding area-form
primitive. This tests that the proof actually uses the finite source
poles, not only rational anti-invariance or exactness of the form.

Observed final run:

    /Users/ert/code/infra/.venv/bin/python research/autonomous-20260922/backward-collision-inverse-max/review-astra/polynomial_coboundary_oracle.py
    INDEPENDENT-POLYNOMIAL-COBOUNDARY-PASS; SymPy 1.14.0; 115 exact checks; 78 complete leading spaces; all-N sharp cancellation identity; explicit degree-34 replay

Oracle SHA-256:

    b72dda8c0ce4967c50cf343bc90751ac1bdd18ac3cc6b9bfca9e723fea426ae3

    VERDICT: PASS WITH SCOPE.
    REVIEWED SCOPE: the complete local leading-coefficient lemma,
      its two actual source applications, global parity, polynomial
      coboundary nonexistence in every degree, its differential variant,
      and exclusion of any polynomial Keller pair identifying all D-pairs.
    FIRST BAD BRIDGE: none.
    REPLACEMENT ARGUMENT: none required.
    CONDITIONAL SUFFIX THAT SURVIVES: actual polynomial Keller collision
      relations must satisfy the polynomial-source primitive condition.
    UNNECESSARY DEPENDENCIES: the secant resultant, Gwozdziewicz's theorem,
      a quotient target, and the three-dimensional control are not used
      to prove this particular coboundary obstruction.
    NON-CLAIMS: no universal nonzero class for arbitrary collision
      relations, no proof that primitive-class vanishing forces a
      collision-free line, and no unrestricted inverse identities.
    REOPENING CONDITION: a changed reflection, loss of either finite
      double pole, a different source subring, or a changed scalar class
      requires a new audit of the valuation and parity steps.

The original geometric countercontrol therefore remains valid at its
reviewed scope, while this continuation proves it cannot test a proposed
argument that genuinely uses the polynomial source primitive. The open
next implication is from that source-forced vanishing, together with
the actual polynomial pair, to nonsurjectivity of its secant map.
