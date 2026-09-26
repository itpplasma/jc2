# Source-line conductor and residual norm algebra

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Worker 3.2, consumer `W16_SCOPE_ASSEMBLY`.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Result: genuine narrowing by an exact source-derived conductor identity and a
finite residual algebra; no source exclusion or W16 promotion.

## Scope and prior frontier

Fix the same hypothetical polynomial Keller pair, its literal rings
`R=C[P,Q] subset A subset S=C[x,y]`, fields `K=Frac(R)`, `L=Frac(S)`,
finite normalizer `Y=Spec(A)`, and source open `X=Spec(S) subset Y`.
Keep the complete boundary and the fixed generator list of its reduced ideal.
Write `mu=[L:K]`, `D=product F_alpha'(g_alpha)` and
`E_(epsilon,alpha)=D delta_epsilon(g_alpha) in A` as in the reviewed packet.
The reviewed conclusion `N_(L/K)(D)/delta_pi in R` remains unchanged.
No Kummer field, new polynomial source, or target-line substitute is used.

The reviewed coordinate-norm result already proves that an actual source line
is closed in Y and maps with residue degree one onto its image. This part of
the assigned mechanism is dominated. Its genuinely different continuation is
the residual finite algebra after base change to that line, and the conductor
of its *possibly self-intersecting* target image. The newest generic-generator
continuation only proves compatible boundary derivative poles; it supplies
neither this conductor nor a target-infinity restriction.

Choose a generic actual affine source line H. Re-express the same source in an
affine frame `(s,t)` with `H=(s=0)` and write its nonzero constant Jacobian as
`kappa`. Set `p=P(0,t), q=Q(0,t), a=P_s(0,t), b=Q_s(0,t)`; then
`a q' - p' b = kappa`, so `gcd(p',q')=1`.
Exclude lines whose image is a component of the target divisor of
`delta_pi N_(L/K)(D)`. Only finitely many actual lines are excluded, since
its nonzero polynomial pullback has finitely many line components. Thus
D, its norm, and the discriminant all restrict nontrivially. Let `T=C[t]`, `C=F(H)`, and let `f(U,V)` be an irreducible equation
of C. The map `psi:t -> (p(t),q(t))` is its finite normalization.

## The actual image conductor

There is a nonzero polynomial c, unique with the chosen equation f, satisfying

```
f_U(p,q)=q' c,             f_V(p,q)=-p' c.                 (1)
f(P(s,t),Q(s,t))=s E(s,t), E(0,t)=kappa c(t).              (2)
```

Moreover, the conductor of `C[p,q] subset T`, extended to T, is exactly `(c)`.
Thus the finite zeros of c count the self-intersection conductor, and (2)
identifies that conductor with the intersection of H and the residual source
curve `E=0`. It is not a ramification divisor of the source map.

For completeness, polynomial parametrization makes H finite over its image
(one nonconstant coordinate gives a monic equation for t). Its closed image
in Y is the original H: a finite immersion is closed. The normalized image
has function field a subfield of C(t), is rational, and has one point at
infinity; hence it is A1. The resulting finite map A1 -> A1 is polynomial,
and its derivative cannot vanish because `(p',q')` never vanishes. Its degree
is therefore one. In particular every finite analytic branch of C is smooth.
This also reconstructs the already-reviewed degree-one argument.

To prove (1), differentiate `f(p,q)=0`; the primitive syzygy of `(p',q')`
is `(q',-p')`. Equation (2) follows by differentiating transversely and using
the *same* constant Jacobian. At a singular image point, factor the completed
plane equation into its distinct smooth branches `f_i`. On branch i, the
scalar in (1) is a unit times `product_(j!=i) f_j|_i`. Its order is therefore
`sum_(j!=i) I(f_i,f_j)`. This is exactly the conductor exponent: a tuple
supported only on branch i lifts to the plane-curve ring precisely when its
entry is divisible by that product. Indeed, its lift must vanish on every
other branch, and the intersection of their principal prime ideals in the
regular completed plane ring is their product. Smoothness of branch i then
permits arbitrary multiples. This proves the conductor assertion, including
nontransverse contacts and more than two branches.

Let `d=deg(projective C)=max(deg p,deg q)`. Its normalization is P1 and there
is exactly one point above target infinity. If `c_infty` is the conductor
exponent there, then the complete conductor formula is

```
deg c + c_infty = (d-1)(d-2).                             (3)
```

This is the plane-curve genus formula: the sum of local delta invariants is
`(d-1)(d-2)/2`, and the total conductor degree is twice that sum. At finite
points this also follows from the branch-intersection calculation above.
The infinity exponent is retained; setting it to zero would be unjustified.
Equivalently, if `N=deg(f(P,Q))`, Bezout on the source line gives
`I_infty(H_bar,{E=0}_bar)=N-1-deg c`, whenever E is nonconstant.
If E is constant this intersection is zero and `N=1, deg c=0`.

## Split off the source sheet

The finite T-algebra obtained from the *actual* normalizer splits as

```
A tensor_R T = T x B,                rank_T B=mu-1.       (4)
```

Here `R -> T` is evaluation at `(p,q)` and the projection onto T is the
restriction `A -> S -> T`. This split is stronger than a divisor ledger.
Normality makes the finite surface A Cohen--Macaulay; over the regular target
surface it is finite locally free. Base change is therefore finite locally
free. The section furnished by H is closed because the morphism is separated,
and open because the map is etale along the source H. It is consequently an
open-and-closed component, proving (4). Generic separability holds because C
is not a discriminant component. Thus B is reduced and its normalization is
a product of finite normal curve algebras over T. The case `mu=1` has an empty
residual algebra and empty sums below.

Write `d_H=D(0,t)`, let `D_B` be the image of D in B, and put
`n_B=Norm_(B/T)(D_B)`. Determinant base change gives the exact identity

```
N_(L/K)(D)(p,q) = d_H n_B.                               (5)
```

No branch of the residual algebra is discarded. In particular its boundary
points include every actual missing-prime contribution met by this source
image, with coincidences and residue multiplicities already in the algebra.

Let `Z_j` be the smooth projective completions of the normalized components
of B, with maps `h_j:Z_j -> P1` of degrees `n_j`, genera `g_j`, and total
number `b_infty` of points over infinity. Put `r=#components`,
`n=sum n_j=mu-1`, and
`eta_z=length_Tz((normalization B)/B)_z` at a finite z.
Choose discriminant equations up to nonzero constants. Since the selected
T factor has discriminant one and splits integrally,

```
ord_z delta_pi(p,q) = sum_(j,w|z)(e_w-1) + 2 eta_z.       (6)
deg delta_pi(p,q) = n+b_infty+2 sum_j g_j-2r
                    +2 sum_(z finite) eta_z.             (7)
```

For (6), the trace-discriminant change between a finite free order and its
normalization is the square of the lattice index; tame curve differents
have exponents `e_w-1`. Residue fields at closed points are C. For (7), apply
Riemann--Hurwitz on each Z_j, retaining its infinity ramification
`sum_(w|infty)(e_w-1)=n-b_infty`, and sum (6) over finite z.
The residual order correction eta is **distinct** from the image conductor
c. Self-intersection of C alone must not be counted as ramification in (6).

## Complete numerator and norm comparisons

For each fixed generator, set `h_alpha=g_alpha(0,t)` and
`k_alpha=(g_alpha)_s(0,t)`. The restricted numerators obey

```
p' E_(P,alpha)|H + q' E_(Q,alpha)|H = d_H h_alpha',
a  E_(P,alpha)|H + b  E_(Q,alpha)|H = d_H k_alpha.         (8)
```

The coefficient matrix has determinant `-kappa`, so it is invertible over T.
In particular at every finite z,

```
min_epsilon ord_z(E_(epsilon,alpha)|H)
 = ord_z d_H + min(ord_z h_alpha', ord_z k_alpha).         (9)
```

Zero functions have order infinity. Thus source-regular cancellation at an
interior zero of the *same* fixed D has no unexplained conductor term. For
each nonzero restricted derivative `v_epsilon=delta_epsilon(g_alpha)|H`,
the full divisor on P1 is exactly
`div(E_(epsilon,alpha)|H)-div(d_H)=div(v_epsilon)`;
at infinity the orders are the negatives of the respective polynomial
degrees. Equation (9) concerns finite points only: the polynomial change of
frame in (8) need not be invertible over the infinity local ring.

Let `D_j` be the rational function on Z_j induced by D_B. At *every* point
z of P1, including infinity, (5) gives

```
ord_z N(D)(p,q) = ord_z d_H + sum_(j,w|z) ord_w D_j.       (10)
```

The norm coefficients are residue degrees, here one, not ramification indices.
There is no lattice-index correction in a field norm. For the already-proved
polynomial `H_D=N(D)/delta_pi in R`, the complete comparison is

```
ord_z H_D(p,q) = ord_z d_H + sum_(j,w|z) ord_w D_j
                 - ord_z delta_pi(p,q).                 (11)
```

It is nonnegative at every finite z. At infinity it states exactly

```
deg H_D(p,q) = deg d_H - sum_(j,w|infty) ord_w D_j
                         - deg delta_pi(p,q).           (12)
```

Equations (3), (6), (7), and (10)--(12) retain both kinds of conductor and all
infinity points of all residual curves. They supply no bound on the poles
of D_j or the genera and infinity data in (7). In particular (12) is not a
new numerical exclusion.

## Hostile controls and the first unresolved implication

The reviewed scalar target-infinity ledger has no actual source-image curve
or residual algebra; it cannot satisfy or refute (2), (4), or (7) without
additional construction. Conversely, none of these identities turns that
formal ledger into a Keller source. The reviewed open-surface stability
control still lacks `R subset A`; it cannot replace the present carrier.

There is an exact all-order hostile control for trying to force `c` to be a
unit from transverse Jacobian equations along H. Take

```
p=t^2, q=t^3-t, f=V^2-U(U-1)^2, c=1-t^2,
P=t^2-h(s), Q=t^3-t-(3/2)h(s)t,
h+(3/4)h^2=s, h(0)=0.
```

In `C[t][[s]]`, the last equation uniquely defines h, and
`J_(s,t)(P,Q)=h'(1+3h/2)=1` exactly. The line image has a node with parameters
`t=1,-1`, conductor `(t^2-1)`, and a smooth unique infinity branch; thus
`deg c=2` and (3) holds for `d=3`. The conductor can also be checked without
normalization software: both `t^2-1` and `t(t^2-1)` belong to C[p,q]; any
conductor element and its product by t must take equal values at 1 and -1,
forcing both values to vanish. Yet h cannot be polynomial, by degrees in
`h+(3/4)h^2=s`. This is a formal exact-J control, **not** a polynomial Keller
source, a realization of A, or a counterexample to the complete hypotheses.

More generally every polynomial immersion `(p,q)` admits a formal exact-J
extension with polynomial t coefficients. Choose `a q'-p'b=kappa`; after
solving through order `s^(m-1)`, cancel a Jacobian error `s^m e(t)` by adding
`-e(t)(a,b)s^(m+1)/((m+1)kappa)` to `(P,Q)`. It changes that row by `-e`
and leaves earlier rows fixed. Induction constructs the entire formal pair,
not merely a checked finite prefix. Polynomial termination in s is the
missing hypothesis in this control.

A second exact control distinguishes monic denominator zeros from genuine
ramification. In the etale algebra `T x T`, the element `(t,-t)` has monic
relation `Z^2-t^2`; its derivative vanishes at t=0 and both differentiated
numerators cancel it, while the algebra discriminant is a unit. The order
`T[(t,-t)]` has index length one at zero and discriminant `4t^2`, exactly the
`2 eta` correction in (6). This is a curve-algebra control only.

`python3 verify_controls.py` checks these polynomial identities exactly,
rejects a mutated Jacobian, and checks a polynomial smooth-image control and
a cusp that fails the immersion hypothesis. Runtime was under one second;
there is no coefficient search or finite-check universal claim.

**First gap.** The full polynomial source has not been shown to force a unit
c on any source line, or an impossible residual infinity/genus/pole condition
in (7), (12). The formal control rules out filling the first gap with
arbitrarily many transverse Jacobian rows absent polynomial termination.
It does not rule out using the actual finite normalizer and complete boundary.

**Surviving conditional suffix.** If an actual source line has unit c, its
finite birational immersion has no self-identifications and is injective.
The reviewed Gwozdziewicz one-line consumer then makes the *same* Keller pair
an automorphism, contradicting a nonempty actual missing boundary. All earlier
norm divisibility and ramification-defect results remain valid independently.

**Next discriminator and changed action.** Replace interior cancellation
counts by the residual source intersection `E(0,t)=kappa c(t)` together with
polynomial termination and residual infinity data. A proof that this
intersection is empty on one actual line closes the uniform consumer; a
claimed proof must fail the explicit nonterminating nodal control. Alternatively,
a new source bound on the right side of (12) must include (7)'s residual
index and all infinity branches. Do not spend another round deriving scalar
norm balance, degree-one line normalization, or finite transverse prefixes.
This formulation transfers to every admitted q,e profile because it uses the
actual source and its finite normalizer, without transferring any q=1 chart row.
