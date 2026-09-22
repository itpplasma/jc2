# Singular partial normalizers still supply the literal retained chart

22 September 2026.  Author proof; no promotion or authoritative status
change.  Base revision `f6a32fc40fafbd32a2098e8617a653afc511c728`.

## Result

Let

```text
R = C[P,Q] subset S = C[x_0,y_0],
Y = Spec(the integral closure of R in Frac(S)),
X = Spec(S) subset Y,
```

come from a plane Keller pair, and let `M` be any missing prime.  Put
`V=X union M`.  Retain the actual-source conclusions that `V` is connected,
affine and normal and that `M_red` is `A1`.  No smoothness of `V` is assumed.
Let `e` be the ramification index of the finite normalization map at the
generic point of `M`.

Then there are polynomial coordinates `(x,y)` of the **original** source,
integers `q>=1` and `n=q+e`, a polynomial `beta(w) in w C[w]`, and a morphism

```text
lambda: A2_(c,u) -> V
```

such that on `u!=0`

```text
x = u^(-q),
y = u^n(c-beta(u^(-1))).                                      (1)
```

For the original functions `P,Q`, expressed in these source coordinates,

```text
A=P o lambda, B=Q o lambda belong to C[c,u],
Jac_(u,c)(A,B)=-q*kappa*u^(e-1),                               (2)
```

where `kappa=Jac_(x,y)(P,Q) in C*`.  The divisor `u=0` maps onto
`M`; the map is generically etale in the normal direction, but can have
tangential degree greater than one.  If `V` is singular, it has the cyclic
quotient description recorded below.  Neither (1) nor (2) makes the cyclic
cover a new Keller source.

Consequently every algebraic chart theorem which proves `u` integral over
the literal ring `C[A,B]` gives the usual retained-reciprocal contradiction,
without a smoothness hypothesis on `V`.

## Proof

Choose a polynomial coordinate `x` with `v_M(x)=-q<0`.  BGV Lemma 11.1 and
Theorem 11.2(1) give the corresponding `A1`-fibration of the sphere-like
surface `V`, with scheme-theoretic infinity fibre `qM`.  Normalize the cyclic
base change `x=w^q`.  Write the resulting normal surface as `Z`.  BGV
Theorem 11.2(3.a),(3.c), in characteristic zero, says that `Z` has the
specific affine open cover obtained by retaining one component of the
reduced infinity fibre and deleting the others, and that every such open is
an `A1`-bundle over `P1_w`.  This theorem assumes only that `V` is connected,
affine and normal with irreducible complement; it does not assume that `V`
is regular.  Its proof further says that the normalized base change is
covered by these smooth bundle opens.  This is the exact external premise
used here, not an inference from affineness of a divisor complement.

Fix one infinity component `L_0`.  On the `A1_u` base chart, `u=1/w`, the
selected bundle open is trivial, hence is `Spec C[c,u]`.  On the retained
`A1_w` chart the normalized base change is `Spec C[w,y]`.  The transition
between two affine-line coordinates is affine-linear, so after rescaling and
translating `c` by a polynomial in `u` it is

```text
c=w^n y+beta(w),  beta in w C[w].
```

This gives (1), and composing the chart inclusion in `Z` with the finite map
`Z->V` gives `lambda`.  This is exactly ADM B0; notably, the construction did
not pass through smoothness of `V`.

At the generic point of `M`, write `1/x=pi^q v` in the DVR
`O_(V,M)`, with `pi` a uniformizer and `v` a unit.  In the normalized base
change, `rho=1/(w pi)` satisfies `rho^q=v`.  Thus the base change is etale at
the generic point of `M`, and `u` is a uniformizer at `L_0`.  The ordinary
different calculation at this codimension-one DVR is therefore unchanged by
any isolated singular point of `V`.  Since the target residue extension is
separable over `C`,

```text
ord_M(dP wedge dQ)=e-1.
```

On the cover chart a direct calculation gives

```text
dx wedge dy=-q*u^(n-q-1) du wedge dc.
```

The Keller equality `dP wedge dQ=kappa dx wedge dy` and generic etaleness at
`L_0` imply `n-q-1=e-1`, hence `n=q+e`, and then the chain rule gives (2).

The functions `P,Q` are elements of `R` and hence regular on the finite
normalization `Y`, in particular on `V`.  Pullback by the actual morphism
`lambda:A2->V` proves `A,B in C[c,u]` on the **entire** chart.  This is the
required polynomiality; it is not a formal expansion near `L_0`.

For completeness, ADM B1--B3 identify what replaces the smooth boundary
splitting.  If `beta=sum b_k w^k`, put

```text
g=gcd(q,{n-k:b_k!=0}).
```

The stabilizer of `L_0` has order `g`, acts by

```text
(u,c) -> (eps*u,eps^(-e)*c),
```

and `gcd(g,e)=1`, `g<=e-1`.  Thus a singular point of `V` is the quotient
`1/g(1,-e)`.  The cover is still generically etale along `L_0`, although
`L_0->M` has tangential degree `g` and may ramify over the quotient point.
The retained-chart argument uses the former fact and never identifies the
cover chart with `V`.

Now define the injective Laurent substitution

```text
iota:S=C[x,y] -> C[c,u,u^(-1)]
```

by (1).  Injectivity follows from the highest `c` coefficient of a nonzero
polynomial in `y`.  We have

```text
iota(R)=C[A,B] subset iota(S) subset C[c,u,u^(-1)].            (3)
```

Suppose a chart consumer proves `u` integral over `C[A,B]`.  By (3), `u`,
and therefore `u^q`, is integral over `iota(S)`.  But
`u^q=iota(1/x)` lies in `Frac(iota(S))`.  The ring `iota(S)`, being
isomorphic to the polynomial ring `S`, is normal.  It would follow that
`iota(1/x)` belongs to `iota(S)`, hence `1/x in S`, impossible for a
polynomial coordinate.  This is the literal RL consumer.  It neither needs
`u` to lie in the original source field when `q>1` nor treats the cyclic
cover as a polynomial self-map of `A2`.

## Degree-coordinate compatibility

The generic linear source normalization from the current common-face packet
does not use ambient smoothness.  On normal affine `V`, choose a generic
linear coordinate `x` of maximal pole order along `M`, independently avoiding
the leading-form zero directions of `P,Q`; choose the complementary `y` and,
if necessary, replace it by `y-lambda*x` to make its pole order strictly
smaller.  The proof in
`research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md`, Section
2, then applies to the same BGV cyclic chart above.  Thus the constant leading
coefficients, ordinary source-degree identification, and its stated first-face
bounds remain available for a singular `V`.  This paragraph imports no
integrality or degree-coverage conclusion from that packet.

## Source audit and boundaries

The primary source checked for this adapter is A. Borisov, O. Gabber and
A. Vasiu, *On endomorphisms of affine spaces and the Jacobian problem*,
arXiv:2609.05746v1, Theorem 11.2 and proof, printed pp. 51--54.  The theorem's
opening hypotheses are connected, affine, normal surface plus an open `A2`
with irreducible complement.  Part (3.a) explicitly gives an affine open
cover of the normalized base change by line bundles; the proof explicitly
constructs an open by deleting all infinity-fibre components except one and
states that these opens cover the normalization.  Part (3.c) supplies the
cyclic `w^q=x` base change in characteristic zero.  These statements do not
assume the original surface smooth.  This is precisely the BGV premise used
in ADM B0 and is independently consistent with its scoped review.

Source-pinned internal inputs:

* `ADM-singular-residue/02-result.md`, B0--B3, author commit
  `2eaebcb90cfb989d067e3c263019309fcad6103b`, and its 22 September Luna
  scoped review (principal B0--B2 reconstruction);
* `W16-SOURCE-ADMISSION/02-proof.md` and its Luna review for the polynomial
  pullback, normal-order, and literal ring arguments, with smoothness removed
  only where B0 supplies the same construction;
* `CI-37e70a97-astra/01-chart-integrality-and-retained-line.md` and its scoped
  review, especially the `q>1` subfield direction.

Non-claims:

* This does not prove `V` or `Y` smooth, and does not select a smooth prime.
* The cover is ramified over the retained line `x=0`; it is not etale over
  the whole source plane and is not a replacement Keller source.
* The chart variable `u` need not lie in `Frac(S)` when `q>1`.
* No universal chart-integrality theorem is proved.  The A1 degree/integrality
  gap survives unchanged, now for every selected prime rather than only a
  smooth selected prime.
* No inverse identity and no case of unrestricted JC2 is concluded here.

