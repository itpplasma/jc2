# Independent Luna Low review: simultaneous source frame and common normalization

25 September 2026. Independent scoped audit of the frozen Astra packet. This
review changes no author file or authoritative graph, queue, or status.

## Frozen input and source read

- Candidate: `../result.md`.
- Frozen base: `97207f9a8d9fd029b9d1f5f1b70e841fe49a3aba`.
- Candidate SHA-256: `99feb636e0d4e9cea282abcd3630574436b1b9e2fc15885eeb157f866c319b4d` (matches `freeze.json`).
- The live checkout is at `a9821efa126dfc16b3aedaae61f5784b6879b955`, the stated unrelated terminal-consumer advance. The packet and frozen inputs were left untouched.
- BGV source checked: Borisov–Gabber–Vasiu, arXiv:2609.05746v1, `sources/bgv-local.txt`, Theorem 11.2 and proof (printed pp. 52–54), Lemma 11.1 (pp. 51–52), and Corollary 11.4 (p. 55). The result uses characteristic zero throughout the Kummer step.
- Local controls reconstructed: the frozen singular-chart Luna review, source-to-chart coverage result, actual-overlap result, and sibling Kummer common-cover result listed in `freeze.json`.

## VERDICT

**PASS** for the stated conditional source-admission theorem and its common-cover / local-map claims.

## REVIEWED SCOPE

For one hypothetical actual plane Keller source with a nonempty finite boundary
of actual missing primes, the packet selects one linear source coordinate with
a pole at every listed prime, applies the admitted BGV chart construction
separately while retaining the same complementary source coordinate, and
realizes the resulting charts in the normalization of the common Kummer field.
The verdict includes the divisor count and local quotient maps asserted for
that normalization.

## FIRST BAD BRIDGE

None found in the reviewed scope.

## Evidence by dependency

### 1. One linear coordinate works at every listed prime

For each `V_i=X union M_i`, BGV Corollary 11.4 applies because the source
normalizer is a connected affine normal surface, `X=A2` is an open embedding,
and the embedding is not surjective. It gives the affine open `V_i`, with
irreducible reduced boundary `M_i ~= A1`; hence `V_i` is connected, affine,
and normal, as required by Theorem 11.2.

The pole-coordinate argument is valid. If both source generators were regular
on `V_i`, then `S` would lie in `O(V_i)`. Restriction to the dense `X`
injects `O(V_i)` into `O(X)=S`, so `O(V_i)=S`; affineness then forces
`V_i=X`, contradicting its boundary. Thus `m_i=min(v_i(x0),v_i(y0))<0`.
In the degree-`m_i` graded piece of the valuation ring, the two initial forms
define a nonzero `C`-linear map `C^2 -> gr_{m_i}`. Its kernel has dimension at
most one, so its projectivization is empty or one point. A finite union of
these forbidden points cannot exhaust `P1(C)`. The chosen `(a:b)` therefore
has `v_i(a*x0+b*y0)=m_i<0` for all `i`. It is nonzero and can be completed
to one invertible linear frame. No condition on the complementary coordinate's
valuation is needed.

### 2. BGV bundle chart, fixed fiber coordinate, and Jacobian exponent

For each `i`, Theorem 11.2 applies to the connected affine normal `V_i`, its
open source plane, and its irreducible complement. Part (1) supplies the
fibration: the chosen `x` has its boundary value at infinity, so it is the
fibration coordinate; its scheme-theoretic infinity fiber has multiplicity
`q_i=-v_i(x)>0`. Parts (3a) and (3c) apply since `char(C)=0` does not divide
`q_i`. The proof of (3a), rather than an inferred generic trivialization,
constructs the affine open by retaining one reduced infinity component and
deleting the others. On its source-side overlap the actual cover is
`Spec C[w_i,y]`, with the same fixed complementary source coordinate `y`.

On the overlap of the two base charts, an affine-line coordinate change has
form `c_i=a_i w_i^d y+b_i(w_i)`, with `a_i` a nonzero constant,
`d` integral, and `b_i` Laurent polynomial: units of
`C[w_i,w_i^(-1)]` are exactly `a_i w_i^d`. Rescaling and translating by a
polynomial in `u_i=1/w_i` removes the nonpositive powers in `b_i`, leaving
`c_i=w_i^d y+beta_i(w_i)`, `beta_i in w_i C[w_i]`. These operations alter
the chart coordinate only; they do not shear or replace the common source
coordinate `y`. This is precisely the fixed-fiber-coordinate point needed
beyond separate existential frame statements.

The chart-adapter control supplies the interior-beta prerequisite for its
stabilizer integer and the singular quotient description. In particular,
`g_i=gcd(q_i,{n_i-k:b_ik!=0})` is defined, divides `q_i`, and is the order
of the component stabilizer. The `g_i=1` and `g_i>1` branches are kept
separate; the latter has the one quotient point of type
`1/g_i(1,-e_i)`, with `gcd(g_i,e_i)=1`. No `g_i<=e_i-1` claim is needed in
the current packet.

The pullback identity is on the whole BGV chart: its morphism lands in `V_i`,
where `P,Q` are regular, so their pullbacks are polynomials. For the exponent,
`x=w_i^{q_i}`, `u_i=w_i^{-1}` and the fixed-coordinate transition give
`dx wedge dy=-q_i*u_i^(d-q_i-1) du_i wedge dc_i`. At the generic point of
`M_i`, the cyclic base change is etale in the normal direction: if
`1/x=pi^q*v` in its DVR, then `rho=1/(w*pi)` satisfies `rho^q=v`, with
`rho` a unit and `q` invertible. The tame different of the finite
normalization at this codimension-one point has exponent `e_i-1`; the target
residue extension is separable in characteristic zero. Comparing orders in
the pulled-back Keller identity gives `d-q_i-1=e_i-1`, hence `d=n_i=q_i+e_i`.
This use is generic along the divisor and does not presume smoothness at its
possible isolated quotient point.

### 3. Common Kummer field and normalization over the source

`x` is a polynomial coordinate, so it is prime in `S`. Eisenstein at `(x)`
shows `T^L-x` irreducible over `K=Frac(S)`. Since `C` contains all roots of
unity, `E=K(z)`, `z^L=x`, is cyclic Galois of degree `L`. For the fixed choices
`w_i=z^(L/q_i)`, each `K_i=K(w_i)` embeds in `E`. The gcd of the integers
`L/q_i` is one, so the fields `K_i` generate `E`; the packet correctly does
not claim an individual `K_i` equals `E`.

The normalization of `X=Spec C[x,y]` in `E` is exactly `Spec C[z,y]`: this
ring is finite and normal over `S`, with fraction field `E`. It therefore
accounts for the entire extension over the source open, including `x=0`.

For each `i`, the map `u_i=t^{r_i}`, `c_i=c_i`, followed by the admitted
`lambda_i`, has source ring `C[t,c_i]`, fraction field `E`, and is normal.
Every element in the integral closure of `O(V_i)` in `E` maps to an element
integral over `C[t,c_i]`, hence lies in `C[t,c_i]`. This gives the claimed
map to `Vhat_i=Yhat|V_i` with the chosen field embedding. On `t!=0` it is the
finite Kummer map over `D_X(x)`; on `t=0` its boundary restriction is the
admitted finite degree-`g_i` map to `M_i`. Thus it is quasi-finite. It is
birational because both function fields are the same embedded `E`. The
normal-target form of Zariski's Main Theorem now gives an open immersion.
No chart is incorrectly identified with an open of the original `Y` when
`q_i>1`.

### 4. Boundary divisors, Galois translates, and local maps

For a prime above `M_i`, the Kummer extension has normal ramification index
`r_i=L/q_i` and residue degree `g_i` (the latter is the stabilizer degree
from the chart adapter). Thus there are `q_i/g_i` primes above `M_i`, and
`(q_i/g_i)(r_i g_i)=L`, consistent with the total extension degree. The
boundary line is open in the unique divisor it meets. Its map to `M_i` is
finite, so it is proper over `M_i`; because `Yhat` is separated over `M_i`,
its image is closed as well as open in that irreducible divisor. It is
therefore the whole divisor. The Galois group acts transitively on primes
above `M_i`, so translates cover every divisor above it. Together with
`Yhat|X=Spec C[z,y]` and the fact that the listed `M_i` are the full boundary,
these opens cover `Yhat`.

At a smooth point of the boundary where the admitted map is unramified,
the completed local map is `C[[u_i,s]] -> C[[t,s]]`, `u_i=t^{r_i}`. At the
quotient point, the map is the restriction of the ambient substitution
`u_i |-> t^{r_i}`, `c_i |-> c_i` to invariants. It does not put `u_i` or
`c_i` individually in the invariant ring. The inherited subgroup has order
`r_i g_i`; quotienting first by its `mu_{r_i}` subgroup and then by the
residual `mu_{g_i}` gives exactly
`C[[u_i,c_i]]^(mu_{g_i}) -> C[[t,c_i]]`. This is compatible with the local
degree count above and correctly treats the chart as the normalization branch
upstairs.

On the source-chart overlap `D(z)`, the gluing formulas are the actual
coordinate substitutions from the same field embedding. Thus all asserted
charts are opens in one `Yhat`, even where their individual Kummer fields are
proper subfields of `E`.

## CONDITIONAL SUFFIX THAT SURVIVES

All of the source-frame, common-field, extension, divisor-cover and local-map
claims survive as stated. The packet's scope lines correctly stop before
literal-ring integrality, source-frame stabilization of `R`, the selected
`q=1,e=2,beta=w` cell, or W16 closure.

## UNNECESSARY DEPENDENCIES

No use of the sibling two-frame Kummer fiber-product result is needed for the
one-common-root construction, though it is a compatible cross-check. No
smoothness of `V_i` along its closed boundary point, residue degree one,
selected chart cell, or source automorphism stabilizing `R` is used.

## NON-CLAIMS

This review proves no literal-ring integrality producer, no W16 exclusion,
and no noninvertible Keller source. The shared frame is a linear
re-expression of the actual source plane; it need not preserve the target
subring setwise.

## REOPENING CONDITION

Reopen if the BGV version/hypotheses or frozen chart adapter changes, or if a
later consumer identifies one of these Kummer charts with the original source
field without accounting for its degree and local maps.
