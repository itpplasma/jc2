# Generic-infinity nonprimitive ordinary composition

21 September 2026. Scratch composition candidate; fresh independent review
required. This note adds no classification and promotes no repository claim.

## Frozen inputs and scope

The composition uses only the following inputs at their reviewed scopes:

- fixed-degree nonbirational closedness and affine-incidence pullback:
  `/tmp/sol-nonbirational-closedness.md`, SHA-256
  `b06bd982c42f646fa946c1971ec942130fbc3c0ddf1ebecca2fa5e224de480a2`;
- C/121, full affine cusp-cell codimension review, SHA-256
  `a767e74b2c70157e185fbee87d644dfc28175bbe2721591b6e628e43842fc12c`;
- C/122--123, directional member repair and review, SHA-256 respectively
  `ba1eedfdf366e9955625a3eee71b089608460f6fb077687e0f32b04c1e881528`
  and `3eaf42c4038bf71df9661e0b1a9cf1bf5e99ae4c54f8efca2dc063aa9a619345`;
- C/124--125, universal affine cusp-incidence group theorem and review,
  SHA-256 respectively
  `766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`
  and `2156ddbf99e70623a49dff7e118dab9e93c69fd8eedd6e2db3348dfd9b07d1b0`.

The closedness lemma is used only together with its stated independent PASS;
this note does not re-review it. C/121 owns the nonprimitive dimension and
generic-infinity geometry. C/122--125 own the corrected line/member mechanism
and universal group. No fixed-`p` codimension assertion is used.

## Supported candidate

Let

    n1=m r,   n2=m s,   m=gcd(n1,n2)>=2,   gcd(r,s)=1,

with `2<=r<s`, and let `0<=c<=n1-1`. Consider the full affine incidence
coefficient space `Z` for

    p'=w a,   q'=w b,

where `deg(w)=c`, `deg(p)=n1`, `deg(q)=n2`, the leading coefficients are
fixed to make `p,q` monic, and both integration constants are retained.
Let `C` be a birational member whose finite singularities are exactly `c`
ordinary cusps and otherwise ordinary nodes.

Assume **generic infinity in this full cell**, in the following strong sense:
the member belongs to an open neighborhood in the **full birational
cusp-incidence parameter space** on which the embedded infinity type and
infinity delta are constant and equal to their generic values. In particular,
the finite delta budget and projection-critical degree cannot change by an
event escaping to infinity. Constancy merely along a separately chosen
ordinary or equisingular stratum is not this hypothesis.

Then the composition below gives

    pi_1(C^2 minus C) = Z.                              (T)

Consequently, importing the existing abelian-complement Keller theorem at
its stated scope, such `C` cannot be a complete nonproper divisor of a
polynomial Keller map.

The restriction `r>=2` is essential. The broader cyclic conclusion under
only `n1>=2`, `n1<n2`, and `gcd(n1,n2)>1` is false; Section 5 gives an exact
generic-infinity ordinary countercontrol.

## 1. The bad parameter set is closed of codimension at least two

For every divisor `k>1` of `gcd(n1,n2)`, the fixed-degree composition locus
`NB_k` is closed, and its pullback to `Z` is closed. Hence

    NB = union_{k>1, k|gcd(n1,n2)} NB_k subset Z

is closed, not merely constructible. Its complement `Z^bir=Z\NB` consists
exactly of birational parametrizations.

C/121 proves, for `m>=2`, `2<=r<s`, and every `0<=c<=n1-1`, that every
`NB_k` has complex codimension at least two in this **full affine** incidence
space. Its estimate uses `S=n1+n2`, `T=S-c`, and

    codim(NB_k) >= ((k-1)/k)(T-k-1)
                 >= (T-3)/2 >= (n2-2)/2 >= 2.          (1)

Here `k|m`, `s>=3`, so `n2=ms>=6`; all displayed edge inequalities hold.
The finite union `NB` therefore also has codimension at least two.

Because `Z` is a complex affine space, general position across a closed
complex-codimension-at-least-two subset gives

    pi_1(Z^bir) = pi_1(Z) = 1.                         (2)

This is the sole use of codimension. It is not transferred to a fixed-`p`
or other linear slice.

## 2. Removing `NB` does not change the universal complement group

Let `Y` be the literal universal affine resultant complement of C/124 over
`Z`; C/124--125 give

    pi_1(Y)=Z                                           (3)

unless `(n2,c)=(n1+1,n1-1)`. That exception cannot occur here because
`gcd(n1,n2)>=2`, whereas consecutive integers are coprime.

Let `Y^bir` be the restriction of `Y` over `Z^bir`. The removed subset

    Y intersect (NB x C^2)

has complex codimension at least two in the smooth manifold `Y`, since it
is the inverse image of `NB` under the affine parameter projection before
intersecting the open resultant complement. General position again yields

    pi_1(Y^bir) -> pi_1(Y)

as an isomorphism. Combining with (3),

    pi_1(Y^bir)=Z.                                     (4)

Thus deleting nonbirational parameters repairs the whole-line obstruction
without changing the universal group.

## 3. The line lemma over the deleted base

The C/122 line lemma remains valid with its affine parameter base replaced
by `Z^bir`. The properties actually used in its proof are:

1. the parameter base is a connected smooth complex manifold with trivial
   fundamental group, supplied here by (2);
2. the resultant is monic of fixed degree in the line coordinate;
3. no whole transverse parameter line lies in the discriminant; and
4. meridians normally generate the complement of a divisor in the simply
   connected base.

The relative van Kampen proof is unchanged. Property 3 now holds uniformly:
every parameter in `Z^bir` is birational, hence a fixed member has finitely
many singular points and a nonconstant degree-`n2` projection has finitely
many critical values. Therefore, for any member parameter off the resulting
directional exceptional divisor `Sigma`, inclusion of its physical
complement into `Y^bir` induces an isomorphism on fundamental groups.

This extension does not assert that `Z^bir` is affine, nor does it need that;
simple connectedness and the stated divisor-meridian argument are the exact
replacement inputs.

## 4. The generic-infinity ordinary member lies off `Sigma`

For the selected birational ordinary member, choose a finite target direction
outside the finite set of tangent, bitangent, tied-singularity, and vertical
exceptions, exactly as in C/122--123. Its finite bifurcation values consist of

    (# ordinary nodes) + c + (n2-1-c)                 (5)

distinct values: one per node, one per cusp, and the simple smooth critical
points of `(beta p'-alpha q')/w` (up to the harmless sign convention).

The extra input needed beyond the coprime C/122 argument is precisely the
generic-infinity hypothesis above. C/121 verifies that, for a birational
ordinary nonprimitive member with generic infinity, constancy of the infinity
delta/type fixes the affine delta budget. The persistent ordinary nodes and
cusps exhaust that budget, and the fixed projection-critical degree prevents
an additional bifurcation event from entering or escaping at infinity.
Consequently the local bifurcation divisor consists of the simple analytic
graphs represented in (5); their number equals its generic transverse degree.
The chosen member is therefore off `Sigma`.

The extended line lemma now identifies its group with (4), proving (T), with
the same meridian marking.

## 5. Exact `r=1` countercontrol

If only `n1>=2`, `n1<n2`, and noncoprimality are assumed, the reduced lower
degree `r=n1/m` may equal `1`. C/121 explicitly assumes `1<r<s`, so its
reviewed codimension theorem does not cover this case. This is not cosmetic:
at

    (n1,n2,c,k)=(2,4,1,2)

the full incidence space has dimension `S-c=5`, while C/121's compositional
parameter bound is

    D=(k-1)+S/k-h0 = 1+3-0=4,

giving codimension only `1`. Thus (2), and hence the present extension of the
line lemma, cannot be inferred. In fact the broad cyclic conclusion itself
fails, rather than merely lacking this proof.

Take

    p(t)=t^2,   q(t)=t^4+t^3.                          (7)

Then

    p'=2t,   q'=t^2(4t+3),   gcd(p',q')=t,

so (7) lies in the full `(n1,n2,c)=(2,4,1)` incidence cell. At `t=0` its
local parametrization is `(t^2,t^3(1+t))`, hence it is an ordinary cusp.
It is birational, with the exact function-field inverse

    t=(q-p^2)/p.

The polynomial target automorphism

    (u,v) |-> (u,v-u^2)

sends its image to the standard cusp `(t^2,t^3)`. Therefore its affine
complement group is the trefoil group

    <a,b | a^2=b^3>  congruent_to  B_3,

which is nonabelian (for example it surjects onto `S_3`) and in particular is
not `Z`.

This member has genuinely generic infinity for the full birational cusp cell.
In the projective chart at the unique point `[0:1:0]`, put `s=1/t` and

    X=p/q=s^2/(1+s),   Z=1/q=s^4/(1+s).

Then `ord_s(X)=2`, while

    Z-X^2 = s^5/(1+s)^2,

has order `5`. Thus the infinity branch has Puiseux pair `(2,5)` and delta
`2`. The nonvanishing coefficient of this order-five term is an open
condition in the full `(2,4,1)` birational incidence space; it is the generic
embedded infinity type. Its delta is minimal/generic there (a unibranch
quartic with initial order `2` needs a first odd characteristic exponent at
least `5`). The affine ordinary cusp has delta `1`, and `1+2=3`, the arithmetic
genus of a quartic, so there are no hidden finite singularities. Hence (7)
satisfies the strong full-cell generic-infinity hypothesis, not merely
constancy inside an artificially selected stratum.

The divisorial bad set is also exact here. The full incidence space has
dimension `S-c=5`. Degree-two compositions have parameters: one coefficient
of normalized `g`, one constant in the monic linear outer polynomial for `p`,
and two lower coefficients in the monic quadratic outer polynomial for `q`,
for dimension `4`. They lie automatically in the `c>=1` derivative-incidence
space through the factor `g'`; generically their derivative gcd has degree
exactly one. Thus the generic nonbirational locus in this full cell is a
codimension-one closed subset, matching the failed estimate above.

This is only a polynomial/source-faithful control of the proposed complement-
group statement. It is not a Keller map or a Keller counterexample, and no
such claim follows from it.

Other `r=1` types are likewise outside the reviewed C/121 scope. The supported
candidate therefore stops at `r>=2`; no classification of the remaining
`r=1` cells is attempted.

## Frontier record

MODE / RESULT: INTEGRATE; the frozen inputs compose to the supported
`m>=2, 2<=r<s` generic-infinity ordinary statement. The originally proposed
larger quantifier range is refuted by the exact `(2,4,1)` cusp control.

EVIDENCE: closedness plus C/121 codimension, two codimension-two general-
position isomorphisms, C/124--125 universal `Z`, and the C/121--123
generic-infinity directional count.

FIRST GAP: none in the stated `r>=2` composition pending independent review.
The broader claim is false, not open: `(2,4,c=1)` has a generic-infinity
ordinary birational member with trefoil complement and a divisorial
nonbirational parameter locus.

SURVIVING CONDITIONAL SUFFIX: for `m>=2`, `2<=r<s`, all `0<=c<=n1-1`, and
the exact ordinary/birational/generic-infinity hypotheses above, the
composition yields cyclic complement and then the existing Keller exclusion.

NON-CLAIMS: no special-infinity, nonordinary, fixed-`p`, arbitrary slice,
reducible curve, or broad `m>1` classification; no new infinity theorem.

NEXT DISTINCT ACTION: independently review this composition, especially the
line lemma over `Z^bir`; formulate any valid `r=1` result separately, since a
universal cyclic conclusion is impossible.
