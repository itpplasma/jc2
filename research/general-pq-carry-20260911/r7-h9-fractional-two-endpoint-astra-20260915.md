# R7-4 B: two endpoint roots do not authorize absorption; a uniform fractional-sector cut

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
This is a continuation of R6, not a claim of universal H9 or JC2 completion.
Conventions: J_(delta,t)(P,Q)=P_delta Q_t-P_t Q_delta.

## Inputs and U2 bookkeeping

Use U1, alpha1-r-collapse-weighted-lattice-20260914.md section 6, and
r6-h9-coupled-atlas-gpt-6-astra-pro-20260915.md sections 13--14. The latter
already proves the endpoint index obstruction and gives rational sharpness
controls for every index. Those results are NOT claimed as new here.
The new point is a family in which BOTH endpoint q-th roots are physical,
followed by an actual complete-pair exclusion of that family.

O1 = negative endpoint modes; O2 = nonpositive digit valuations;
O3 = noncoprime effective indices; O4 = literal versus adapted degree.
The original U1 endpoint datum and every marked polynomial-image condition
are retained. No projection is imposed on a subtracted remainder.

## B1. Exact limit of the proposed absorption

For a nonzero rational function Q over C, Q^(A/q) with gcd(A,q)=1 belongs
to C(delta,t) if and only if q divides EVERY prime-divisor multiplicity
of Q. The implication needed here is immediate by valuations:

    U^q=Q^A  =>  q*ord_P U=A*ord_P Q.

Conversely, factor Q in the rational function field's UFD numerator and
denominator; divisibility of all exponents constructs the root, with a
constant root available in C. Thus in the R7 target q not dividing cont(Q),
a physical subtraction by this fractional power is unavailable.

Alpha1 avoids this case because its valuation-one boundary divisor forces
an integer resonance. At a general nonprimitive corner the physical
character gives divisibility at the boundary vertices, not at every
interior prime divisor. Adding the other endpoint's leading exponent
congruences alone still does not bridge this distinction.

The following construction makes this failure explicit while satisfying
an exact nonzero rational source equation. It is stronger than a purely
angular or artificially ramified control, but is NOT a marked solution.
This step addresses O3; it records rather than discards O1's actual modes.

## B2. A physical two-endpoint family for every even q>=2

Let q>=2 be even, b=q/2+1, and set

    Q=delta^(q^2/2)*t^q*(1+delta^(q*b)*t^q),
    U=delta^(q+1)*t^2
      +(1/q)*delta^(1-q^2/2)*t^(2-q).                 (B1)

Then all the following assertions hold for EVERY even q:

    wt_(-1,b)(Q)=D=q, wt_(-1,b)(U)=1,
    J(Q,U)=(q-1)*t, p=1, T=(p+1)b-1=q+1,
    gamma=(T-D)/D=1/q,
    (W,E)=(2q,q(q+1)), gcd(W,E)=q,
    cont_div(Q)=1.                                   (B2)

In particular q divides gcd(W,E) but does not divide cont_div(Q).
Both endpoint q-th roots exist in the ORIGINAL coefficient field:

 at t=0:
    Q^(1/q)=delta^(q/2)*t
             *(1+delta^(q*b)*t^q)^(1/q)
             in C(delta)((t));

 at t=infinity:
    Q^(1/q)=delta^(q+1)*t^2
             *(1+delta^(-q*b)*t^(-q))^(1/q)
             in C(delta)((t^-1)).                    (B3)

These are complete formal binomial series with integer t exponents and
rational delta coefficients. Their endpoint leading monomials are both
q-th powers. Nevertheless there is NO q-th root in C(delta,t).

### Proof, including the source and the actual pole

Put delta=tau^-1, t=tau^b*v. Then

    Q=tau^q*A(v), U=tau*N(v),
    A=v^q(1+v^q), N=v^2+(1/q)v^(2-q).

Direct differentiation, for symbolic integer q, gives

    q*A*N'-A'*N=(1-q)*v.                              (B4)

Indeed the v^(q+1) contributions cancel, leaving (1-q)v.
The determinant d(delta,t)/d(v,tau) is tau^(b-2), whereas
J_(v,tau)(tau^q A,tau N)=tau^q*(A'N-qAN'). Thus (B4) gives
J_(delta,t)(Q,U)=(q-1)t with the sign in (B2).
The weights and endpoint exponents in (B2)--(B3) follow directly from
(B1). Since q is even, gcd(2q,q(q+1))=q.

Each nonzero root of 1+v^q is simple. Equivalently
1+delta^(q*b)t^q has distinct prime factors t-c*delta^-b in
C(delta)[t], each of multiplicity one. Hence cont_div(Q)=1 and the
valuation test of B1 forbids a rational q-th root. Formula (B3) is just
the binomial expansion in each of the two genuine endpoint completions.
Finally 1-q^2/2<0, so U has an ACTUAL pole along delta=0; the two terms
have different t exponents and cannot cancel it. QED.

This does NOT assert that the roots' finite windows reconstruct a common
rational root. They reconstruct two branches in two different completions.
It does NOT assert that U is regular or descends. Those missing properties
are essential and are not supplied by physical lattice symmetry.

O1: both complete endpoint series, including negative powers, are explicit.
O2: there are no digit-sign assumptions. O3: the nonintegral index is
real, despite both endpoint exponent tests. O4: no adapted degree is inferred.

## B3. A complete-pair theorem that goes beyond the rational control

**Theorem (source-gap-one simple-root cut).** Let an actual regular Laurent
pair have a joint common-power exposed face

    F_face=Q^m, G_face=Q^n, gcd(m,n)=1, 1<m<n,

at primitive normal (-a,b), a,b>0. Let Q have positive pole weight D,
and let the nonzero leading source be c0*t^p, so T=(p+1)b-a. Suppose

    T=D+1,

and the angular polynomial Q(tau^-a,tau^b*z)/tau^D has a SIMPLE nonzero
root beta. Then such an actual pair cannot exist.

This consumes precisely R3-H9 Theorem 5's reviewed p=W simple-root
source-gap statement. It does not assume the R6 primitive theorem or an
opposite-endpoint condition for a rational subtraction.

### Proof

Make the substitution on the COMPLETE pair, delta=tau^-a, t=tau^b*z.
Its determinant in (z,tau) is a*tau^(b-a-1). The transformed pair has
upper tau-degrees mD,nD and common leading coefficient A(z)^m,A(z)^n,
where A has a simple zero at beta. The leading source is

    a*c0*z^p*tau^(T-1)=a*c0*z^p*tau^D.                (B5)

It is a unit coefficient at beta because beta and c0 are nonzero.
All lower source terms stay lower. All transformed coefficients are regular
at beta. To check the last statement without an endpoint shortcut, a
monomial delta^k*t^i, k>=0 and i bounded above, becomes

    tau^(bi-ak)*z^i.

At any fixed tau-degree, i is bounded below as well as above; thus only
finitely many original indices contribute. Its coefficient is a Laurent
polynomial in z, regular at every nonzero beta. The same holds for the
complete regular series category used in Theorem 5.

Expanding at z=beta therefore gives exactly that theorem with W_new=D,
a simple common root and source degree p_new=D. This is impossible. QED.

The proof also excludes T=D by its p=W-1 clause, but that integral
resonance was already handled in R6. The new use here is T=D+1.

O1 is handled by the finite-contribution argument on the complete pair.
O2 is bypassed by direct substitution. O3 is handled by retaining the
coprime original m,n and the actual weight D, not replacing them by mD,nD.
O4 remains a separate adapter obligation; the assertion is a local exclusion.

## B4. Uniform exclusion of the entire two-endpoint family

If a joint face in an actual marked or regular Laurent pair is Q^m,Q^n
with Q from (B1), every nonzero root of z^q(1+z^q) is simple. Moreover
D=q and T=q+1. The theorem in B3 excludes it for EVERY even q>=2 and
EVERY coprime 1<m<n. The source gap is strict since (m+n)q>q+1.

Thus the family is simultaneously:

- a genuine obstruction to the proposed lattice-only integer absorption,
  even when both endpoint roots are available; and
- an infinite nonprimitive sector that IS excluded for complete pairs,
  by following a simple root instead of subtracting a nonexistent kernel.

The rational source control is not confused with an actual marked pair.
The actual exclusion uses the extra regularity of the complete F,G.

## Checks, prediction repair, and first gap

The independent checker differentiates the PHYSICAL pairs for q=2,4,...,14,
checks both endpoint exponent lattices and simple nonzero roots, and checks
the full coordinate determinant and the transformed source. It does not
supply the universal quantifier; the formulas and proofs above do.

The first frozen prediction had the physical source sign reversed: it used
(1-q)t. Direct derivatives at q=2 gave +t. Rechecking the determinant shows
that J_(v,tau) is the NEGATIVE of the angular operator in (B4). The corrected
physical identity is +(q-1)t. This failed prediction and its correction are
recorded in the checker; no zero/nonzero conclusion or exponent was changed.

FIRST GAP: general nonprimitive faces need not have T=D+1 and need not
possess a simple nonzero angular root. For them the fractional kernel is
still not rational, and a new complete-pair argument is required. Having
roots in both endpoint completions is not that argument. The full marked
source-contact exits, including all three retained H9 degree families,
are not excluded here. No B16, Res_j, or mu_3 stratum is promoted.
