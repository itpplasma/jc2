# Full retained-residue test for the short D0 survivors

24 September 2026. Exact coefficient calculation in the fixed source frame.
This classifies the four reviewed D0 survivor families against the named
D0/E/M residue marks; it makes no source-existence or descent claim.

## Frozen chart and mark convention

Keep the original coordinates throughout:

    t=xy, B=x^3*y^2, x=B/t^2, y=t^3/B.

At the generic point of D0, `B=B0+O(t)` with `B0` an arbitrary nonzero
residue, and the ordered mark is `ord(t)=1` together with the retained
residue parameter `B0`. The other fixed charts are

    E: B=1+t*s,
    M_i: B=1+i*t+t^2*w_i,  i=0,1.

The E residue is `s|_{t=0}`. On each of the two separately labelled M charts
the residue is `w_i|_{t=0}`. Preservation below means these residue parameters
are fixed pointwise, with the labels `M_0,M_1` unchanged. This tests the
specified valuations and residues, not an unprovided infinite formal jet or
any additional coordinate-bound marking.

Whenever a branch has `t'=lambda*t*(1+Delta)` and
`B'=kappa*B*(1+Delta)^3`, its exact transformed coordinates on the unchanged
charts are

    s' = [kappa*(1+t*s)*(1+Delta)^3 - 1]
         / [lambda*t*(1+Delta)],
    w_i' = [kappa*(1+i*t+t^2*w_i)*(1+Delta)^3
            - 1 - i*lambda*t*(1+Delta)]
           / [lambda^2*t^2*(1+Delta)^2],  i=0,1.

These formulas keep each original chart and label fixed; the residue actions
below follow by taking the indicated t-adic residues.

## Coefficient-complete falsifier: the two swapped branches

For the second affine family write

    X=b0*y,  Y=C*x+D*y+w,  b0*C != 0.

(Here `b0` is an affine coefficient, not the chart function `B`.) Direct
substitution gives

    t' = b0*C*t * (1 + (w/(C*B))*t^2 + (D/(C*B^2))*t^5),
    B' = b0^3*C^2*(t^5/B)
         * (1 + (w/(C*B))*t^2 + (D/(C*B^2))*t^5)^2.

Thus `ord_D0(t')=1` for every allowed coefficient choice, but
`ord_D0(B')=5` and the retained B-residue becomes zero. This is a complete
falsifier for the whole branch, including arbitrary `D,w`; it also implies
that on E, `s'=(B'-1)/t'` has a pole of order one, and on either fixed M_i,
`w_i'=(B'-1-i*t')/(t')^2` has a pole of order two.

For the reduced `alpha o beta` family use the reviewed condition
`A=0, u=-B_a*c`, where `B_a` denotes the outer affine y-coefficient. The
composite in the original coordinates is exactly

    X=lambda*y,       Y=mu*x+q(y)+nu,
    lambda=B_a*b,     mu=C*a,
    q(y)=C*p(y)+D*b*y,  nu=D*c+w,

with `lambda*mu != 0`. Hence

    t'=lambda*mu*t * (1 + t^2*(q(y)+nu)/(mu*B)),
    B'=lambda^3*mu^2*(t^5/B)
         * (1 + t^2*(q(y)+nu)/(mu*B))^2.

The bracket is a unit with residue one, since `q(y)+nu` is regular at `y=0`.
Again `ord_D0(t')=1` but `ord_D0(B')=5`, for every permitted coefficient
and translation. The D0 residue is lost, E has an order-one pole in `s'`, and
both original M labels have order-two poles in `w_i'`. Neither swapped branch
can preserve all specified marks; no coefficient cancellation can change this.

## The two nonswapped branches

For the affine family `C=0,w=0`, write

    (X,Y)=(a*x+b*y+u,d*y),  a*d != 0.

Set

    Delta = (u/(a*B))*t^2 + (b/(a*B^2))*t^5,
    lambda = a*d,  kappa=a^3*d^2.

Then exactly

    t'=lambda*t*(1+Delta),   B'=kappa*B*(1+Delta)^3.

Retaining the D0 residue pointwise requires `kappa=1`. On the fixed E chart,
this gives `s'|E=(1/lambda)*s`; retaining its residue pointwise requires
`lambda=1`. The two equations imply `a=d=1`. With those values, the M
residue action on both original labels is

    w_i'|M_i = w_i + 3*u,  i=0,1.

Thus both M residues are retained exactly when `u=0`. The full surviving
part of this affine branch is therefore

    (x,y) -> (x+b*y,y),  b in C.

For the triangular family `beta=(a*x+p(y), b*y+c)` with `c=0`, put

    Delta = t^2*p(t^3/B)/(a*B),
    lambda = a*b,  kappa=a^3*b^2.

The exact formulas are

    t'=lambda*t*(1+Delta),   B'=kappa*B*(1+Delta)^3.

D0 residue preservation forces `kappa=1`, and the fixed E residue forces
`lambda=1`; together these give `a=b=1`. With these values the fixed M
residues satisfy

    w_i'|M_i = w_i + 3*p(0),  i=0,1.

Therefore full preservation of the named D0/E/M residues is equivalent in
this branch to `a=b=1`, `c=0`, and `p(0)=0`. Its surviving maps are exactly

    (x,y) -> (x+h(y),y),  h in y*C[y].

The affine survivor is the degree-at-most-one overlap of this triangular
family. A concrete nonidentity full residue survivor is
`(x,y)->(x+y^2,y)`. It keeps D0's B-residue, fixes the E residue s, and fixes
both separately labelled M residues w_0,w_1 in the original frame.

## Scope of “global” and boundary

Every surviving map is a polynomial automorphism with determinant one. If
precomposed with an existing Keller pair, it keeps the full Jacobian and the
target pair; the induced finite-normalizer identification over the identity
target transports intrinsic target-labelled primes. The explicit calculation
above additionally fixes the named source-coordinate D0/E/M residues, without
permuting `M_0` and `M_1` or changing coordinates. It does not show that an
arbitrary extra completion incidence, chosen pencil, Q54 frame datum,
minimal-degree predicate, or unlisted global mark is preserved. Those require
their exact definitions and a separate transport check.

For `h(y)=O(y^N)`, `N>=1`, the same exact formulas have `Delta` of order at
least `3N+2` in t. Consequently the residue marks above are fixed; any
additional finite jet can be fixed by taking N sufficiently large, as in the
reviewed marked-shear result. This is not an assertion that a nonzero shear
fixes every coefficient of the full formal charts.

## Frontier record

- **Mode/result:** FALSIFY then classify. The two swapped survivor families
  fail the retained D0 residue uniformly in every coefficient. The other two
  intersect the specified residue stabilizer in the upper shears
  `x -> x+h(y)`, `h(0)=0`.
- **Claim/scope:** Complete for the four D0 survivor families in
  `SOURCE_AUTO_SHORT_WORDS_D0`, against the fixed chart parameters above.
- **Evidence:** Exact factorizations in the original coordinates; no bounded
  coefficient search or coordinate relabelling.
- **First gap:** Any additional coordinate-bound global mark not listed in
  this packet needs an exact definition and transport computation.
- **Nonclaims:** No actual Keller source exists by this argument; no
  terminating normalization, decreasing invariant, full automorphism
  stabilizer theorem, or JC2 conclusion follows.
- **Next distinct action:** If a downstream consumer needs more than the
  stated D0/E/M residues and intrinsic target labels, name those exact marks
  and test them on `x -> x+h(y)`.
