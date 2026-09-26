# R4 scalable-residual audit

24 September 2026. Evidence lead; no status promotion. Audited checkout base and
`origin/main`: `061ec7d2c27abf19288bc585be142a29ab13d451`.

## Finding

The exact original-source closure at `(mu,f,r)=(11,2,4)` is valid at its
reviewed scope. The composition review checks one common polynomial mate,
the same smooth finite normalizer, two disjoint actual missing curves
`E,E'` with `u|E=w^4`, `v|E=w^6`, `u|E'=U(z)`, `deg U=4`, the complete
three-polar divisor, the same marked stabilization, and all six incidence
passports. It excludes the `s>0` passports by smoothness and the three
`s=0` passports by same-mate arguments. The fresh four-double review verifies
the finite scalar census, each finite blowdown contribution `kn`, and the
single infinity branch from each actual `A1` curve.

The scalable part is the **contact accounting**, conditional on a source-
admissible common model. The exact contradiction is not scalable from these
inputs: it uses pole total 11, three poles, four terminal centers, the
passport equation `a+2b+2s=4`, and quartic coefficient/resultant equations.
Those counts change with the projection degree and pole divisor. No reviewed
argument bounds the new center multiplicities uniformly in even `r`.

Chau's common-frame condition leaves a genuine arithmetic survivor: in the
cusp frame `D: v^2=u^3`, a companion normalization with degree pair
`(r,3r/2)` and the same leading scalar is compatible with Chau exactly when
`r` is even. The literal `r=5` source packet is empty (`deg v=15/2`), as
already checked in S01; I do not repeat that application review. The
unbounded scales and even `r>=6` remain open. They give a nonempty *necessary
source domain*, not an example of a Keller source.

## Structural and numerical ingredients

| Ingredient | Reusable content | Limitation |
|---|---|---|
| Two actual disjoint `A1` missing curves and one mate | Their strict transforms stay disjoint on a common resolution; the mate and residue maps must remain those of the same source. | Generic rational functions chosen independently on the two curves do not qualify. |
| Smooth full normalizer and infinity filling | C3/index-two smoothness and filling of every infinity branch are source-local inputs in the exact carrier; smoothness is what makes the Cartier-fibre argument work. | Reapply the exact local contracts for any changed prime pattern; the exact closure does not cover arbitrary singular support. |
| Marked stabilization | Three generic polar sections give one common rational coordinate on the exact rational carrier. The same marked sections determine all four contractions. | For variable pole count, the remaining sections and every tail incidence must also be retained. Generic rationality alone does not preserve the original open source. |
| Blowdown/contact identity | On a complete common resolution, disjoint source curves give image intersection equal to the sum of multiplicity products at all blowdown centers; the remaining term is their full contact at `u=infinity`. | This is bookkeeping until a source-derived center and valuation ledger is supplied. Equal infinity slopes require leading coefficients and higher terms. |
| `mu=11`, three poles, four centers, `a+2b+2s=4` | These fix the exact finite census and the four-double contradiction. | They are numerical, not stable under changing `r`, `mu`, or the pole divisor. The quartic resultant is specific to the degree-four residue map. |

The proof's infinity mechanism does scale conditionally. If a common product
model has image curves `H_E,H_E'`, if `d_E=deg(t|E)` and
`d_E'=deg(t|E')`, and if both restrictions are birational onto their images,
then their classes are `d_E F_u+4F_t` and `d_E' F_u+r F_t`. Thus

\[
 H_E\cdot H_{E'}=r d_E+4d_E'.
\]

If `I_infinity` is the complete local intersection of their unique branches
over `u=infinity`, and `m_{i,p}` are strict-transform multiplicities at
every finite common blowup center, disjointness on the source resolution gives

\[
 \sum_{p\text{ finite}}m_{E,p}m_{E',p}+I_{\infty}
   =r d_E+4d_E'.
\]

If the two branches have different limiting `t`-values, `I_infinity=0`. If
they have the same limit but unequal transverse slope ratios, then
`I_infinity=min(4 delta_E',r delta_E)`; for equal slope ratios the leading
coefficients and further terms are needed. The formula is exact, but the
current global-contact pilot/G11 adapter work already identifies this general
identity. It supplies no new R4 obstruction without the actual source ledger
and a same-mate inequality.

## One precise candidate assertion

**Even-r source-preserving joint-model/contact bridge (open; not established).**
Take an actual plane Keller pair in one fixed target frame whose complete
nonproper support has the exact R4 two-prime pattern: `D: v^2=u^3` and one
`A1` component `D'`; actual primes `E(3,2)` and `E'(2,1)`; the normalizations
are `u|E=w^4, v|E=w^6` and `u|E'=U(z), deg U=r`, with `r>=6` even and
`deg(v|E')=3r/2`. Require the common Chau leading invariant to agree with the
cusp's, the full normalizer to be smooth after the actual infinity filling,
and the generic `u`-fibre to be rational with at least three distinct mate-pole
sections. The degree `mu` and number/orders of poles are not fixed.

The assertion is that the *same* three-section coordinate `t` has one
source-derived common resolution `W -> A1_u x P1_t` which: (i) retains the
original plane `A^2`, the same mate, every actual missing prime, and every
polar section;
(ii) is birational on both actual prime normalizations; (iii) lists every
finite and infinitely-near incidence, every contraction, the vertical
Jacobian divisor, and the full infinity contact; and (iv) satisfies the
intersection identity above. It removes the exact `r=4`, `mu=11`, three-pole
and exact four-center/six-passport hypotheses from the **adapter**, while
retaining a real Chau-compatible source class. It does not claim an exclusion,
and it covers only the rational `k>=3` branch, not an elliptic generic fibre.

The intended consumer would combine this ledger with the divisor of the same
mate on `E,E'` to derive one uniform pole/contact obstruction for all even
`r>=6`, with no degree-by-degree `r=6,r=8,...` census. No reviewed result
currently supplies that uniform inequality. Without it, the displayed identity
has unconstrained degrees and center multiplicities and cannot exclude a
source.

## First falsifier and admission risk

The reviewed G02 tail control is the first cheap falsifier of any proof that
uses only a common generic coordinate and birational residue restrictions:
blow up the marked product point for `P:y=0` and the branch
`E0(s)=(x,y)=(s^4,s)`. The one-mark tail meets `E0` at the fibre node, away
from `P`; contracting it makes the image of `E0` meet `P` with multiplicity
one. This is not an even-r Keller source and does not refute the assertion
above. It shows exactly what its source-level incidence/Jacobian ledger must
control. A genuine source falsifier would be an allowed even-r source where
a proposed contraction discards a retained `A2` point, lowers either residue
field degree, or leaves an unrecorded finite/infinity contact.

The first checkpoint for any future attempt is therefore the source adapter
itself: establish or refute the complete tail/component incidence and vertical
Jacobian ledger before doing a same-mate calculation. G11 gives the same
warning at its selected degree-two cross-ratio stratum: the five marked node
values and section contacts do not determine the prime-component allocation
or the infinity jets.

## Recommendation

The record supports maintenance of the reviewed exact `(11,2,4)` closure, but
not a protected scalable R4 lane now. The only scalable formula is already a
general blowup identity, and the actual source-preserving adapter is precisely
the missing bridge highlighted by G02/G11. The exact R4 contradictions offer
no uniform consumer once their fixed counts are removed. Reopen one bounded
source-adapter package only if a source-derived incidence/Jacobian producer or
a same-mate inequality appears; do not start an `r=6`, `r=8`, or finite-r
census queue.
