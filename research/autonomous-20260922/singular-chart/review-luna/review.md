# Independent Luna audit: singular-source retained chart

22 September 2026.  Mode: `REVIEW` / fresh reconstruction.  This report does
not edit the author proof, PLAN, graph, route ledger, or any authoritative
status.

## Frozen packet

* Base: `f6a32fc40fafbd32a2098e8617a653afc511c728`.
* Author proof: `research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md`.
* Proof SHA-256: `28d11da5b7dcc9b1018842f6030abaf22325eba98639556f1804aa1bee3af324`.
* Exact untracked patch SHA-256: `ee8e3ab8ad7fdad4016518bc3e27941ed4fe5f3c7a96ccf24bd6a0331d7545ed`.

I read the primary BGV version independently: A. Borisov, O. Gabber and A.
Vasiu, [*On endomorphisms of affine spaces and the Jacobian problem*,
arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1), Theorem 11.2 and its
proof, printed pp. 51--54 (also Lemma 11.1 and Corollary 11.4).  The BGV
input is `QUOTED-CHECKED` literature evidence here, not a project-local
formal proof.

## Verdict

**VERDICT: REPAIR (then PASS WITH SCOPE).**  The singular-chart mechanism is
correct under the actual partial-open hypotheses and the quoted BGV theorem,
but the author packet starts with an unproved necessary choice of a source
coordinate having a pole on `M`.  The packet also uses the stabilizer integer
`g` before explicitly recording the nonzero interior beta coefficient needed
to define it, and it states the `g<=e-1` quotient bound without the author
packet's required hypothesis `g>=2`.  These three scoped repairs have exact
repairs below; neither requires making `V` smooth.  After them the adapter
supplies the whole retained chart and its polynomial pullbacks, not merely
formal expansions.

The earlier W16 coverage audit correctly left the singular selected-prime
cell open for its then-stated smooth-source theorem.  This packet is a new
carrier adapter: it passes through the normalized Kummer cover and does not
prove that `V` is smooth.  Thus it can repair the *source-to-chart* gap, if
accepted by the coordinator, while leaving W16 degree coverage and literal
chart integrality open.

## Reviewed scope and first bad bridge

The intended statement is for an actual plane Keller pair

```text
R=C[P,Q] subset S=C[x0,y0],  X=Spec(S) subset
Y=Spec(integral closure of R in Frac(S)),
V=X union M,
```

where `M` is one actual missing prime and `V` is connected, affine and normal
with reduced boundary `M ~= A1`.  No regularity of `V` is assumed.  The
conclusion under review is the existence of an original-source coordinate
frame, a normalized cyclic-cover chart `lambda:A2_(c,u)->V`, the polynomial
pullbacks `A=P o lambda`, `B=Q o lambda`, and the monomial Jacobian with
`n=q+e`, followed by the literal normality consumer.

The first unsupported bridge in the packet is its line 55:

```text
Choose a polynomial coordinate x with v_M(x)=-q<0.
```

This is true, but it is not a consequence written in the packet and cannot
be silently treated as a source coordinate supplied by the cyclic cover.

### Exact repair: a pole coordinate exists

Restriction gives an injective map `O(V) -> O(X)=S`, because `X` is dense.
If both original coordinates `x0,y0` were regular on `V`, then
`S=C[x0,y0]` would lie in `O(V)`.  The reverse inclusion follows because
every global function on `V` restricts to a polynomial on `X`.  Hence
`O(V)=S`; since `V` is affine this would give `V=X`, contradicting the
nonempty missing prime `M`.  Therefore one source coordinate has negative
`M`-valuation.  A generic linear combination of the two coordinates has the
maximal pole order

```text
q=max(-v_M(x0),-v_M(y0)) > 0.
```

This proof uses only normality, affineness and the actual open plane, not
smoothness.  It supplies the missing `x` in the author proof.  For the
degree-normalized variant, choose the complementary linear `y` generically
so the top homogeneous parts of both `P` and `Q` have nonzero `y`-leading
coefficients.  If `v_M(y)=-q`, then `h=res_M(y/x)` satisfies
`P_d(1,h)=0` (and similarly for `Q` as needed), because lower total-degree
terms have strictly larger valuation.  The polynomial `P_d(1,T)` is a
nonzero polynomial over algebraically closed `C`, so `h` is constant.  The
linear shear `y -> y-hx` then gives `v_M(y)>-q`.  This is the generic-frame
step used by the common-face packet and is likewise independent of ambient
smoothness.

Dependency reconciliation: this repair is an explicit reuse of the already
scoped same-source-coordinate lemma in `W16-DEGREE-COVERAGE/02-result.md`
§2, independently reconstructed in its Luna review (lines 58--68 and
70--82).  It is not a newly invented theorem requiring another review chain.

## External applicability and the actual carrier

For the actual source, BGV Corollary 11.4 supplies the affine partial open
and reduced `A1` boundary for each missing prime; in this review those facts
are also allowed as the packet's standing source conclusions.  Apply BGV
Lemma 11.1 to the chosen source projection `x`.  Its extension sends `M` to
the infinity point.  In the proof of Theorem 11.2(1), the corresponding
projection is the `A1`-fibration

```text
sigma:V -> P1_x,
sigma^(-1)(A1_x)=X,
sigma^*(infinity)=qM.
```

Theorem 11.2 opens with only connected affine normal surface, open `A2`
embedding, and irreducible complement.  It does not assume that `V` is
regular.  In characteristic zero, Theorem 11.2(3c) permits the actual cyclic
base change `P1_w -> P1_x`, `x=w^q`.

Let `Z` be the normalization of `V x_(P1_x) P1_w`.  Over the actual source
open, normalization is exactly

```text
Spec C[w,y] -> Spec C[x,y],  x=w^q,
```

not an abstract replacement source.  BGV's proof on printed p. 53 takes the
reduced components `L_i` of the fiber over the unique point above infinity,
deletes all components except one, and proves each resulting open

```text
Z_i = Z minus union_(j != i) L_j
```

is affine and an `A1`-line bundle over `P1_w`; these `Z_i` cover `Z`.  This
is the required carrier statement.  It is stronger than a formal
neighborhood assertion and does not infer affineness from a generic Cartier
complement argument.

Fix `L_0`.  Over `A1_u` with `u=1/w`, the line bundle (or affine-line torsor)
trivializes, so the entire open `Z_0|A1_u` is `Spec C[c,u]`.  On the overlap
`C[w,w^(-1)]`, an automorphism of the affine-line coordinate over the base is
affine-linear.  Therefore, after a constant rescaling and translation of
`c` by a polynomial in `u`,

```text
c = w^n y + beta(w),  beta(w) in w C[w],
y = u^n(c-beta(1/u)).
```

The inclusion of this whole chart in `Z`, followed by the finite map
`Z -> V`, is the actual morphism `lambda:A2_(c,u)->V`.  Thus `u=0` is an
actual boundary line of the chart; the displayed source formulas on `u!=0`
are their Laurent expression in the original source coordinates, not a
formal parametrization asserted only near `L_0`.

There is a small second repair for the later `g` notation.  BGV supplies
affineness of `Z_0`; if all coefficients of `beta` in degrees
`1,...,n-1` vanished, then `beta=w^n h(w)`, and the cover-coordinate change
`y -> y+h(w)` would make the transition linear.  The resulting total space
would contain its zero-section `P1` as a closed complete curve, impossible
for the affine `Z_0`.  Hence an interior beta coefficient exists before
writing `g=gcd(q,{n-k:b_k != 0})`.  High beta terms are not silently removed:
an original-source shear changes beta only by `w^n C[w^q]`.

This is also an explicit reuse of the existing scoped W16 source-admission
lemma and review (`W16-SOURCE-ADMISSION/02-proof.md` §6 and its Luna review,
lines 215--225), including the warning that the cover-coordinate change is
not an allowed arbitrary source change.  It is not an additional unreviewed
mathematical claim.

## Generic normal direction and the different

At the generic point of `M`, write in its DVR

```text
1/x = pi^q v,
```

with `pi` a uniformizer and `v` a unit.  On the Kummer base change,
`rho=1/(w pi)` satisfies `rho^q=v`; since `q` is invertible in `C` and
`rho` is a unit, this is etale at the generic point of every component over
`M`.  This argument is intentionally only generic: it does not assert that
the cover is etale at the singular closed point of `V`.

Let `e` be the normal ramification index of the original finite normalization
`pi:Y->Spec(R)` at `M`, and let `f` be its residue degree.  At the target
generic divisor `D=pi(M)`, choose a transverse parameter `s` and a tangent
parameter `t`.  Locally `s=a*pi^e` up to a unit.  The residue extension of
function fields is separable in characteristic zero, so `dt` is nonzero in
the tangent direction and

```text
ord_M(pi^*(ds wedge dt)) = e-1.
```

This is the tame DVR different calculation; it does not require `f=1` and
does not use smoothness of `V` away from its generic codimension-one point.
On the selected cover chart,

```text
dx wedge dy = -q*u^(n-q-1) du wedge dc.
```

The selected cover is etale in the normal direction at its generic boundary
point, so the two-form order is unchanged there.  Pulling back the original
Keller identity `dP wedge dQ=kappa dx wedge dy` gives

```text
n-q-1=e-1,  hence n=q+e,
Jac_(u,c)(A,B)=-q*kappa*u^(e-1).
```

The original residue degree `f` is allowed to be arbitrary.  It must not be
confused with the stabilizer/tangential degree `g` below.

## Quotient geometry and the cover guard

With `beta=sum b_k w^k`, set

```text
g=gcd(q,{n-k : b_k != 0}).
```

The deck stabilizer of `L_0` has order `g`.  On its chart it acts as

```text
(u,c) -> (eta^(-1)u, eta^n c),   eta^g=1,
```

or, with `eps=eta^(-1)`, `(u,c)->(eps u,eps^(-e)c)` because `n=q+e` and
`g|q`.  If `gcd(g,n)>1`, a nontrivial subgroup fixes `L_0` pointwise,
contradicting the generic etaleness just proved.  Thus `gcd(g,n)=1` and
`gcd(g,e)=1`.  For `g>1`, the only boundary fixed point is `c=0`; the local quotient is

```text
1/g(1,-e mod g),
```

and `L_0 -> M` has tangential degree `g`, potentially ramified at that one
quotient point.  The bound `e>=g+1`, hence `g<=e-1`, is only the `g>=2`
case covered by ADM B3.  More explicitly in that case, invariance of a
monomial `u^r c^s` is `g | (ns-r)`.  A nonzero `c^0` coefficient of the
Jacobian can only pair, up to swapping `A,B`, a pure-`u` monomial `u^r`
with a linear-`c` monomial `u^(r')c`; both exponents are positive and
`r+r'=e`.  The first condition gives `g|r`, so `r>=g`, while `gcd(g,n)=1`
gives `r' != 0 mod g` (and in particular `r'>=1`).  Thus `e>=g+1`.
Also `gcd(g,e)=1` follows from `g|q`, `n=q+e`, and `gcd(g,n)=1`.  For
`g=1` the stabilizer is trivial, every boundary point is fixed by it, and
the only retained conclusion is the smooth/trivial-quotient case; if `e>=2`,
`g<=e-1` is then tautological, but it is false for `g=e=1`.  This is a
scope repair to the author's quotient summary, not a defect in the chart or
RL argument.  The quotient check is local and does not turn the cover into
a smooth original source.

For `q>1`, the map over the retained original plane is explicitly ramified
along `w=0`, i.e. along the original source line `x=0`; its Jacobian there is
`q w^(q-1)`.  On `u!=0` the chart only sees `x!=0`, and at `u=0` it maps to
`M`.  Consequently `A2_(c,u)` is a chart in a finite Kummer cover, not the
original source plane.  Even when `e=1` makes the displayed polynomial
Jacobian constant, no inverse/source-coordinate conclusion may be descended
from this cover.  In the genuinely singular case `g>=2`, the inequality
`g<=e-1` already forces `e>=3`.

## Polynomial pullbacks and literal normality

The morphism `lambda` has the entire affine chart as its domain.  Since
`P,Q in R` are regular on the actual finite normalization `Y`, their
pullbacks are honest polynomials

```text
A=P o lambda, B=Q o lambda in C[c,u],
```

not merely formal series at `u=0`.  On the dense `u!=0` locus they equal the
Laurent substitutions from the source formulas.

Define the Laurent ring map from the original source by

```text
iota:S=C[x,y] -> C[c,u,u^(-1)],
x |-> u^(-q),  y |-> u^n(c-beta(1/u)).
```

It is injective: for a nonzero polynomial of positive `y`-degree, its top
`c` coefficient is `u^(na) P_a(u^(-q))`, which is nonzero.  Hence

```text
C[A,B]=iota(R) subset iota(S) subset C[c,u,u^(-1)].
```

If a chart consumer proves `u` integral over the literal `C[A,B]`, then `u`
and `u^q` are integral over the larger normal ring `iota(S)`.  But
`u^q=iota(1/x)` lies in `Frac(iota(S))`, even though `u` need not lie in the
original source field when `q>1`.  Normality would imply
`iota(1/x) in iota(S)`, hence `1/x in C[x,y]`, contradiction.  This is the
correct `q>1` map direction and uses neither a chosen inverse branch nor a
replacement Keller source.

## Precise status change and non-claims

After the two repairs above, the adapter can change the source-admission
statement from

```text
actual source + selected smooth V  -> W16 chart
```

to the conditional, source-faithful statement

```text
actual source + any missing prime M
  -> connected affine normal V with M=A1
  -> BGV Kummer-cover chart (possibly quotient-singular downstairs)
  -> polynomial A,B and literal retained-ring inclusion.
```

This directly addresses the old W16 audit's `Sing(Y) intersect M` gap.  It
does not by itself promote a graph node or close the route: BGV is an external
quoted premise, and the remaining universal chart-integrality/degree-cover
producer is unchanged.  In particular it does not prove that `u` is integral,
does not give a monic eliminant in `C[A,B]`, and does not prove any inverse
identity or unrestricted JC2.

Dependencies minimized for this adapter: actual finite-normalization source
interface; BGV Lemma 11.1, Theorem 11.2(1),(3a),(3c) and (where the quotient
description is retained) its p. 53--54 proof; the elementary tame DVR
different; and the literal normality argument.  The prior smooth W16 review
and the degree-coverage packet are consumers/compatibility checks, not
premises for the singular chart itself.  No independent finite oracle was
needed: the decisive steps are the exact external theorem and the displayed
valuation/transition identities, while an oracle cannot validate literature
applicability.

## Audit record

```text
VERDICT: REPAIR (scoped adapter passes after exact repairs)
REVIEWED SCOPE: any actual missing prime with V=X union M connected affine
                normal and M_red=A1; BGV characteristic-zero Kummer chart;
                n=q+e, polynomial pullbacks, quotient guard, literal RL.
FIRST BAD BRIDGE: unproved existence of x with v_M(x)<0; g is also used
                  before the interior-beta prerequisite is stated; the
                  g<=e-1/fixed-point sentence is overscoped to g=1.
REPLACEMENT ARGUMENT: O(V)=S would force V=X if both source coordinates
                      were regular; BGV affineness rules out beta with no
                      interior term; ADM B3 restores g>=2 for the
                      e>=g+1 quotient bound.
CONDITIONAL SUFFIX THAT SURVIVES: after those repairs, full chart ->
                                  polynomial A,B/J -> literal normality
                                  consumer, for arbitrary residue degree.
UNNECESSARY DEPENDENCIES: smoothness of V, residue degree one, a global
                          etale/free cover, or a new Keller source.
NON-CLAIMS: universal u-integrality, degree coverage, inverse identities,
            and unrestricted JC2.
REOPENING CONDITION: a change in the BGV version/hypotheses, or a consumer
                     that treats the Kummer chart as the original plane.
```
