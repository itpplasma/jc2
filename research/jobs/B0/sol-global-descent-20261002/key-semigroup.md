# Local key chains and the missing global descent

2 October 2026. Consumer `B0_NEW_GLOBAL_INPUT`. Task 2 of the Sol
source-faithful global-descent investigation. Reader: the controller assessing
whether a local approximate-root mechanism changes the global obligation.
Author derivation and precise block; no independent review or promotion.

## Quantified result

Before: an arbitrary actual polynomial Keller pair in the admitted literal
rectangle class has no established key-chain descent of its original source.
Retain `S=C[x,y]`, `R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`,
`J(P,Q)=kappa!=0`, `gcd(r,s)=1`, `1<r<s`, and `beta!=0`. The residual
`gcd(u,v)>=3`, every normalizer `q,N`, and arbitrary finite polynomial
supports remain allowed. No primitive `N=1` identity is assumed.

After: for every infinity branch of every factor of the SAME reduced curve

    T=Q^r-beta^r P^s=0,

there is a finite local key chain with an explicit strict gcd decrease,
complete branch semigroup, and exact total-conductor constraints from both
actual outputs. These constraints reproduce the existing marked adjunction
identities. They supply no marked sign and no decrease of the Keller pair.
Thus **NO NEW INFORMATION for the source-global B0 consumer**. The useful
output is the exact distinction between local termination and the missing
source-to-source adapter.

`T` is reduced: a repeated irreducible factor would divide both partials of
`T`, hence `J(P,T)=r*kappa*Q^(r-1)`. It would then divide `Q` and, from
the equation of `T`, also `P`, contradicting the constant Jacobian.
On each normalization component the actual target parameter is

    zeta_i=P^A*(Q/beta)^B,  Ar+Bs=1,
    P=zeta_i^r,  Q=beta*zeta_i^s.

These are identities in its function field. They retain the signs and
branches of the actual components. Neither an auxiliary root field nor a
new plane source is introduced.

## Complete local semigroup

Fix one infinity branch `b`. Choose a projective chart with local infinity
equation `xi=0` and transverse coordinate `eta` centered at its point. Its
normalization has a primitive parameter `t` and convergent expansions

    xi=t^ell,  eta=sum_(k>=1) a_k*t^k,  ell>=1.

The coordinate `xi` is NOT the target parameter `zeta_i`. Remove the terms
of `eta` whose exponents are multiples of `ell` before the first
characteristic exponent. Let `b_j` be, successively, the smallest exponent
with nonzero coefficient not divisible by the previous gcd. Set

    e_0=ell,  e_j=gcd(e_(j-1),b_j),  n_j=e_(j-1)/e_j,
    v_1=b_1,
    v_j=n_(j-1)*v_(j-1)+b_j-b_(j-1),  j>=2.

Primitivity gives `e_h=1`; otherwise the entire branch field would lie in
`C((t^e_h))`. Every step divides `e` by at least two, so
`h<=floor(log_2 ell)`. For `ell=1`, use the empty chain. This is a uniform
termination argument over arbitrary supports, but only for this fixed
branch. There is no bound on the characteristic exponents or required
Puiseux truncation length.

For `j=1,...,h`, truncate `eta(t)` strictly before exponent `b_j` and form
the product of `eta` minus its DISTINCT conjugate truncations under
`t -> omega*t`, `omega^ell=1`. Call this polynomial `F_j(xi,eta)`.
Its coefficients are invariant finite sums of nonnegative powers of `t`,
so `F_j` belongs to `C[xi,eta]` and is monic of `eta`-degree
`ell/e_(j-1)`. Evaluating on the branch gives

    ord_t F_j=v_j.

Indeed differences between conjugates first occur at the characteristic
exponents. Counting the conjugates that first separate at each exponent
gives exactly the displayed recurrence for `v_j`.

The intrinsic branch semigroup is

    Gamma_b=<ell,v_1,...,v_h>.

A direct basis argument proves this equality, including all tails. The
monomials `prod_j F_j^a_j`, `0<=a_j<n_j`, have distinct `eta`-degrees
from 0 through `ell-1`, hence form a triangular monic basis over `C[[xi]]`
for the Weierstrass branch algebra. Their values
`lambda_a=sum_j a_j*v_j` are distinct modulo `ell`: use
`gcd(ell,v_1,...,v_j)=e_j` and eliminate the last exponent successively.
Consequently coefficients in `C[[xi]]` cannot cancel the lowest values
of distinct basis terms. Every nonzero element has value
`lambda_a+ell*k`, `k>=0`; the converse follows by taking these monomials.

This basis also gives the complete intrinsic conductor exponent

    c_intr(b)=sum_j (n_j-1)*v_j-ell+1.                  (1)

The maximal minimal representative of a residue class modulo `ell` is
`sum_j(n_j-1)*v_j`; subtracting `ell` gives the largest missing integer.
In the empty-chain case the result is zero, as required for a smooth
branch with transverse infinity coordinate.

For each `j`, `n_j*v_j` has a unique representation

    n_j*v_j=a_0*ell+sum_(i<j) a_i*v_i,
    a_0>=0,  0<=a_i<n_i.

The representation exists by the preceding residue classes; nonnegativity
follows from `sum_(i<j)(n_i-1)*v_i<v_j`. Matching leading coefficients
therefore gives an exact source-local cancellation

    ord_t(F_j^n_j-C_j*xi^a_0*prod_(i<j) F_i^a_i)>n_j*v_j,
    C_j!=0.

This is a cancellation of germs on one branch. It supplies no replacement
of either original output and makes no assertion about other branches.

## Total conductor and the Keller constraint

At the same infinity point retain EVERY other analytic branch, including
branches belonging to the same global irreducible factor. Let

    c_tot(b)=c_intr(b)+sum_(b'!=b) I(b,b').             (2)

Here `I` is actual local intersection multiplicity at that point. Equation
(2) is the complete reduced-plane-curve conductor exponent; intrinsic
conductor alone would omit all the other terms.

Let `d=deg T`, `M=(r-1)(s-1)`, and homogenize the same `T` in the chart
`x=1/xi, y=(eta+a)/xi`. On component `i` put `alpha_i=dx/T_y`, with
the other partial used where necessary. The exact chart identity is

    alpha_i=-xi^(d-3)*d xi/F_eta,
    ord_b(alpha_i)=(d-3)*ell-c_tot(b).                (3)

To check the exponent without discarding any branch, the branch derivative
has order

    ord_t(f_b,eta)=sum_j(e_(j-1)-e_j)*b_j
                 =c_intr(b)+ell-1.

Each other local factor contributes its intersection multiplicity. Since
`ord_t(d xi)=ell-1`, equation (3) follows with the stated sign. A change
of projective chart changes the local generator by a unit.

Both original outputs enter through their EXACT Jacobian, not just their
weighted highest forms. Restricting `J(P,T)=r*kappa*Q^(r-1)` to the
component and differentiating `P=zeta_i^r` gives

    alpha_i=(beta^(1-r)/kappa)*zeta_i^(-M)*d zeta_i.   (4)

The signs in (3) and (4) are consistent: `dP=J(P,T)*dx/T_y` along
`T=0`, whereas `dQ=-kappa*dx/P_y` along a fibre of `P`.

Equations (1)--(4) yield the complete source-derived local constraints:

| Target value on branch | Target order | `(d-3)*ell-c_tot(b)` |
|---|---:|---:|
| `zeta_i=zeta_0 in C*` | `a=ord_t(zeta_i-zeta_0)>=1` | `a-1` |
| `zeta_i=0` | `a=ord_t zeta_i>=1` | `(1-M)*a-1` |
| `zeta_i=infinity` | `n=-ord_t zeta_i>=1` | `(M-1)*n-1` |

The generic-centred source admission excludes missing zero points when its
hypotheses apply. The table keeps them visible rather than importing that
admission silently. Every unramified missing finite point remains marked
and contributes zero. A fibre-of-`P` calculation would concern a different
curve and cannot replace these identities on the actual `T`-curve.

## First unsupported global bridge

Local Weierstrass monicity is automatic after completing at a branch. The
literal rectangle frame need not be monic in either source variable. A
generic linear source change can make both polynomials monic in one
variable, but changes the literal rectangle and its boundary frame. Even
that monicity does not identify a chosen branch with the complete infinity
support or turn its keys into target coordinates.

The local keys above are polynomials in reciprocal projective coordinates.
Pulled back to `L`, they generally have source denominators, depend on
the chosen branch, and need not lie in `S` or `K`. Their strict local gcd
decrease supplies neither a polynomial Keller replacement `(P',Q')` nor
transport of `mu=[L:K]` or noninverse behavior. Improving one contact order
does not decrease a source-global measure while retaining the other places.

Even polynomiality in `S` would leave a field-transfer obligation. The
reviewed same-source fact `S intersect K=R` forces a polynomial key lying
in `K` into the original target ring. The first target discrepancy satisfies

    J(P,Q^r-beta^r P^s)=r*kappa*Q^(r-1),

so replacing `Q` by that discrepancy fails the Keller condition. Its
target-coordinate determinant is nonconstant as well.

For the complete marked finite set, substituting (1),(2) into the needed
conductor inequality reduces it to

    sum_(b in B_fin)(a_b-1)<=0.

All summands are already nonnegative by (4). A proof would therefore have
to force every missing finite branch to be unramified, or otherwise
exclude the source. The semigroup basis, characteristic-gcd termination,
total conductor, and total intersection identities do not supply this
producer. This is exactly the existing marked allocation gap, expressed
in key-chain data.

The named failure condition is a nonmonic or multiple-infinity source
extension for which a chosen local key has denominators or affects only
one branch. Such a source is allowed by the current hypotheses until an
actual source theorem excludes it. No Keller counterexample is asserted.
Existing rational exact-J controls in the source-cross packet retain
complete local adjunction while violating polynomial source extension;
they bind only the inference obtained by dropping that extension condition.

## Surviving suffix and provenance

If a new full-source argument supplies the SAME marked conductor bound,
the existing strict finite-ramification lower bound yields the direct
contradiction. No key-chain descent is then needed. A transformation route
instead requires an explicit legal source-producing map, retention of all
branches and both outputs, preservation of noninverse behavior, a strict
well-founded decrease, and a terminal inverse theorem. None is constructed
here. The original global claim remains open.

Frozen base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Tracked input patch SHA256:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
Full hashes of every consulted mathematical input, including the uncommitted
primitive-H candidate, are in
`/tmp/jc2-key-semigroup-sol-20261002/freeze.json`; the exact tracked input
patch is preserved beside it. The principal inherited identity packet is
`research/jobs/B0/joint-factor-divisors/source-cross/astra-ultra-wave-20260926/result.md`,
sections 2--3. Its open marked producer is preserved verbatim in scope.

No finite search, case-based universalization, host access, cluster work,
state edit, commit, push, or new literature transfer was used. Independent
review of any claimed new lemma is still required before promotion.
