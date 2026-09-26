# Global Keller coframe on the Nori resolution: exact output and missing datum

22 September 2026. Independent theorem attempt at base
`f6a32fc40fafbd32a2098e8617a653afc511c728`.  This note changes no
authoritative status.  Its result is an obstruction to one proposed bridge,
not an exclusion of the low-margin sector.

## Scope and question

Keep the reviewed smooth one-prime residue-one setting

```text
R=C[P,Q] subset S=C[x,y],  X=Spec S subset Y,
Y smooth, Y\X=M=A1, and div_Y(dP wedge dQ)=(e-1)M.
```

The last equality uses the actual Keller equality
`dP wedge dQ = c dx wedge dy` on `X`, continued as an equality of rational
two-forms on `Y`, together with the reviewed assertion that `M` is the sole
ramification divisor and has index `e`.  The attempted bridge was to pull
this coframe through the full finite target resolution and deduce either
`E_fin < B_infty` or positive polar loss when `E_fin >= B_infty`.

## Exact transport identity

First let `sigma:T'->A2_(P,Q)` be any sequence of finite point blowups.
Normalize the main
component of `Y times_(A2) T'`, and replace it by a smooth model `Z` if
needed.  Write

```text
g:Z->Y,       phi:Z->T'.
```

On `Z`, equality of the two pullbacks of the same rational two-form gives
the divisor identity

```text
(e-1) g^*M + K_(Z/Y) = phi^* K_(T'/A2) + R_phi.       (1)
```

Indeed

```text
div_Z(g^*(dP wedge dQ))
  = g^* div_Y(dP wedge dQ) + K_(Z/Y),

div_Z(phi^* sigma^*(dP wedge dQ))
  = phi^* K_(T'/A2) + R_phi,
```

and the forms are identical.  Further source blowups add the same relative
canonical contribution to both descriptions, so they cannot strengthen
(1).  Formula (1) includes every divisor above every finite branch; it is not
a one-knot or one-center calculation.

For the full resolution, including infinity, choose a smooth completion
`bar Y` on which the rational target map is resolved, and replace the target
by `P2`.  If `H_infty` is the target line at infinity, then
`div_(P2)(dP wedge dQ)=-3H_infty`.  Put

```text
A_infty = div_(bar Y)(dP wedge dQ)-(e-1)bar M,
```

so `A_infty` is supported on `bar Y\Y`.  The full identity is

```text
(e-1)g^*bar M + g^*A_infty + K_(Z/bar Y)
  = phi^*(-3 sigma^*H_infty + K_(T'/P2)) + R_phi.       (2)
```

Thus including every infinity point exposes an additional source-infinity
divisor; the affine coframe and Nori scalars do not determine it.

Equations (1)--(2) are the complete divisor-theoretic content of transporting
the coframe alone.  They are the usual canonical/ramification identities for
the normalized base change.  In particular, their target coefficients are discrepancies in
`K_(T'/A2)`, while

```text
E_fin = sum_b mult_b(C)
```

is the linear sum of strict-curve multiplicities at target blowup centers.
There is no identification of these two collections of coefficients.
Intersecting (1) does not repair this: it introduces the intersection matrix,
degrees of exceptional covers, and the full ramification divisor `R_phi`, none
of which is determined by `E_fin`, `B_infty`, or the scalar source ledger.

## Local falsifier for a polar-loss consequence

The reviewed maximal-index germ already shows that no coefficientwise
consequence of (1) can say that finite resolution cost forces nonzero polar
loss.  For arbitrary `m>=1` and `e>=2`, put

```text
w=u-v^m,
P=u,
Q_v=w^(e-1) U(u,v),        U(0,0) nonzero.
```

Then

```text
dP wedge dQ = w^(e-1) U(u,v) du wedge dv,
```

so the ramification divisor is exactly `(e-1)M`, `M=(w=0)`, and `d(P,Q)`
has rank one everywhere on `M`.  A generic inverse target line is smooth,
so its polar loss is zero.  Nevertheless the image of `M` has characteristic
pair

```text
(m, m(e-1)+1)
```

and full linear target-resolution cost `em`, which is arbitrarily large.
Normalized base change by every finite blowup in that resolution satisfies
(1) tautologically.  Equation (2) adds the undetermined source-infinity
divisor.  Thus even the exceptional coframe identities plus all
local germs cannot turn large `E_fin` into positive polar loss.  The hostile
literal `(3,4)` cusp (`m=3,e=2`) is the smallest supplied instance: cost six
and polar loss zero.  Its failure to be a global Keller source is not visible
to (1).

## First invalid bridge and precise replacement object

The first invalid bridge is

```text
exceptional vanishing of the transported Keller 2-form, with its
source-infinity divisor suppressed,
    => a bound on the target linear resolution cost E_fin.
```

Exceptional vanishing measures canonical discrepancy plus ramification, not
the linear multiplicity cost.  The coframe also forgets the fact that `x,y`
are the two global polynomial coordinates of `X=A2`; many local pairs of
functions have the same wedge.

A genuinely stronger global object must retain the functions, not only their
wedge.  A minimal candidate is a common smooth compactification (or resolved
graph) carrying both rational maps

```text
(x,y): bar Y --> P2_source,       (P,Q): bar Y --> P2_target,
```

together with, for every boundary divisor `D`, the valuation vector

```text
(v_D(x), v_D(y), v_D(P), v_D(Q)),
```

the boundary intersection matrix, and the incidence of the completed
`bar M` with all other boundary components.  Principal-divisor relations for
`x` and `y` and the requirement `Gamma(X,O_X)=C[x,y]` are global data absent
from (1) and from the hostile target/local/scalar control.  A viable next
identity would have to use these valuation/principal-divisor constraints to
relate all finite exceptional trees simultaneously to the infinity tree.
Without such a producer, the transported coframe supplies no additional
Nori-margin inequality.

## Result record

```text
MODE / RESULT: FALSIFY; the coframe-only bridge stops at (1)--(2).
CLAIM AND SCOPE: (1) for finite base change and (2) for the full resolution.
EVIDENCE: divisor-of-pulled-back-form calculation and the arbitrary-(m,e)
          rank-one germ family.
FIRST GAP: produce a global principal-divisor/valuation identity for x,y
           that couples every finite tree to the infinity tree.
SURVIVING CONDITIONAL SUFFIX: any independently produced E_fin<B_infty still
          feeds the reviewed Nori consumer.
NON-CLAIMS: no low-margin exclusion and no realization of the hostile curve.
NEXT DISTINCT ACTION: analyze the resolved two-map graph and its boundary
          valuation matrix; do not continue with the 2-form alone.
```
