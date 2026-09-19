# Independent review 137: strong global control and second cohomology

## Frozen inputs

- Packet: `research/r30-general-polar-rules/frontier-survivor-gluing-20260919/07-strong-global-control-and-second-cohomology.md`
- Frozen `HEAD` / `origin/main`: `1da8f5b17a4dd81c3031acb327cca77dda90c5c3`
- Original review-137 packet SHA-256 before repair: `733e949894816b337d63baeb55134c446e960dc1e1a5850242db1dc7fbad8822`
- Original review-137 report SHA-256 before repair: `832e65d9480921056f2a280dc79f7ecf94de405c904d9686b09d9f3eb956c200`
- Packet SHA-256 after repair: `7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415`
- Packet worktree-diff SHA-256 after repair: `5b9fb73ec8ece492922af5ca3ed5685c6296a5e7d1be85b78a28d38579b6d484`

The requested `c93d58c2` was already superseded by the current integration
commits. The packet was byte-identical from that commit through the prior
review; this freeze includes only the sentence-level repair requested by the
controller. Concurrent PLAN, proof-graph, route-ledger, and neighboring-review
changes were not used or modified.

## VERDICT: PASS WITH SCOPE

The Kulikov source control, boundary calculation, explicit de Rham forms,
residue/Bezout independence, etale coefficient identity, and quotient/H2
interpretation are valid under the packet's stated hypotheses. The one
unsupported inference identified in the first review has now been replaced in
the packet by the exact period/nonexactness argument. The resulting
cohomological control remains conditional and strictly negative, not JC2.

## REVIEWED SCOPE:

### Kulikov attribution and scope

Adjamagbo's primary text, [arXiv:1210.5281](https://arxiv.org/html/1210.5281),
defines the point `P`, the quadratic net `Q_i`, the nodal cubic `R`, the
generic conic `C`, and the complement of the two strict transforms. It
attributes to Kulikov the rational, simply connected surface and the
unramified geometric-degree-three map to `A2`. Its Theorem 1 supplies
affineness, smoothness, rationality, factoriality, simple connectivity, and
constant units. The packet correctly preserves that attribution and says the
1993 proof was not reconstructed. The source is not `A2`; this is a control
surface, not a polynomial Keller counterexample. The packet also correctly
does not claim that this example satisfies the repository's polynomial
parametrization or trace-moment conditions.

For smooth source and target of equal dimension over `C`, the everywhere
unramified map has invertible differential and is etale. Its geometric degree
only supplies generic finiteness; no finiteness of the morphism is silently
used in the later derivation argument.

### Boundary and H2 calculation

For the blow-up `Z=Bl_p(P2)`, the divisor classes are

    [R_tilde]=3H-2E,   [C_tilde]=2H-E.

Thus the self-intersections are `5` and `3`, and the intersection is `4`.
Bezout gives six intersections in `P2`; the two transverse branches of the
node consume intersection multiplicity two at `p`, leaving four distinct
transverse points for a generic conic. Both strict transforms are `P1`, and
the exceptional curve is retained in the source. Therefore the two-component
SNC boundary has Euler characteristic `2+2-4=0`, while `chi(Z)=4`.

The component classes form a unimodular basis of `H2(Z)` (coefficient
determinant `-3+4=1` up to sign). Equivalently, the restriction matrix is
unimodular; the displayed boundary intersection matrix
`[[5,4],[4,3]]` has determinant `-1`. Since `Z` is rational,
`H1(Z)=0`, and the pair exact sequence gives

    H2(Z,B_inf) ~= H1(B_inf) ~= C^3.

The dual graph has two vertices and four edges, so `H1(B_inf)` has dimension
`4-2+1=3`. Excision identifies the relative group with `H2_c(X_K)`, and
Poincare duality for the smooth real four-manifold identifies its dual with
ordinary `H2(X_K)`. Algebraic de Rham comparison then gives
`dim H2_dR(X_K)=3`. No target graph has been substituted for this full source
boundary.

### Explicit forms and residue/Bezout independence

The homogeneous form `Omega` is horizontal for projective scaling. Since
`h_i` has degree two and `r*q` has degree five, `h_i Omega/(r*q)` is a
well-defined rational two-form on `P2`. Its only divisorial poles are along
`R` and `C`. At `p`, `h_i` has order at least two, `r` order two, `q` order
one, and the blow-up pullback of `Omega` has order one. Hence the total order
along `E` is zero or positive, so the forms are regular on `X_K`.

At each of the four transverse residual intersections, the local two-torus
period is a nonzero common factor times

    h(z_j) / J(r,q)(z_j).

If a nonzero linear combination `h` has all four periods zero, it vanishes at
all four residual points. It also has ambient order at least two at the node,
so the local intersection inequality gives
`I_p(R,{h=0}) >= 2*2 = 4`. The four residual zeros contribute at least four
more. Since `R` is irreducible and `deg(R) deg(h)=3*2=6`, Bezout gives the
contradiction `8 <= 6`. Therefore the residue period map is injective on the
three-dimensional span of the `h_i`. Exact forms have zero periods, so the
three regular forms give independent de Rham classes; the previous dimension
calculation makes them a basis.

This is a valid degree-uniform argument for the stipulated generic conics. It
does not require solving the four intersection coordinates.

### Etale volume form, regular coefficients, and the quotient

For any basis `q,q_1,q_2` of the quadratic net, the projective Jacobian
identity is

    d(q_1/q) wedge d(q_2/q) = lambda*r*Omega/q^3,

with `lambda != 0`: the homogeneous Jacobian is a nonzero cubic defining the
same ramification cubic, and a basis change changes it by a scalar. Thus
`omega=dU wedge dV` has the asserted form. The functions
`b_i=h_i q^2/r^2` have no pole away from the deleted strict transform of `R`,
and their valuation along `E` is at least `2+2-4=0`; hence they are regular on
`X_K`. Multiplication gives exactly

    b_i*omega = lambda*beta_i.

Because the map is etale, `dU,dV` is a basis of the regular one-forms and the
lifted derivations `D_U,D_V` commute. On the affine source, the top de Rham
quotient is therefore

    H2_dR(X_K) = B_K/(D_U B_K + D_V B_K) * omega.

The denominator is a sum of vector-space images, not an ideal. The preceding
period argument makes the classes of the `b_i` a basis of this quotient. The
packet also correctly observes that `omega=d(U dV)` and every polynomial
target multiple is exact by integrating in `U`; these facts do not make the
source classes exact.

### Applied scoped repair

The packet now uses the required direct argument: if `b_i=F(U,V)` for some
`F in C[U,V]`, choose a polynomial `G` with `partial_U G=F`. Then

    b_i*omega = d(G(U,V) dV),

so `b_i*omega` is exact. Equation (9) would make `beta_i` exact, contradicting
the nonzero independent period class proved above. Thus each `b_i` is outside
`C[U,V]` for the certified cohomological reason; no inference from
`X_K` not being the plane remains.

### Trace, source-versus-Kulikov, and boundary caveats

The trace warning is correct. A field trace of a nonzero source function or
class can vanish, and for this nonproper generically finite map the trace may
have target poles. The packet makes no injection or nonvanishing claim and
does not identify source exactness with exactness after scalar trace.

The general formula

    dim H2(X) = beta_1(dual graph of B_inf)

is valid under the stated hypotheses: `Z` rational, `B_inf` connected SNC with
rational components, and `H2(Z)->H2(B_inf)` an isomorphism. Without that
isomorphism, the exact pair sequence must be used; positive-genus components
also add `H1` terms. The sentence that an `A2` source cannot contribute a full
boundary cycle should be read under these same hypotheses (or via the actual
full exact sequence), not as a conclusion from `H2(A2)=0` alone. The packet
correctly keeps the full source boundary distinct from the finite target
identification graph.

The Ramanujam surface is only an infinity-topology control; no etale map from
it to `A2` is asserted. Passing this source-cohomology negative control does
not identify a source with `A2` and does not prove JC2.

## FIRST BAD BRIDGE: none within the repaired reviewed scope

The prior unsupported inference has been removed and replaced exactly as
above. No source, boundary, residue, Jacobian, or quotient step remains
unsupported within this review. The first open downstream bridge is still a
source-faithful transfer of these classes (or of a target cycle) through the
actual Keller cover and its field trace.

## EVIDENCE:

The repaired packet, source attribution, and construction were checked against Adjamagbo's
primary text at `https://arxiv.org/html/1210.5281`, including its definition
of the Kulikov surface/morphism and Theorem 1. The remaining claims follow
from the displayed divisor classes, the pair exact sequence, local blow-up
orders, transverse residue formula, Bezout, and the etale de Rham complex.
No CAS replay was needed for a new identity; the homogeneous Jacobian identity
is the standard determinant formula for ratios of a basis of equal-degree
forms.

## REPLACEMENT ARGUMENT: none remaining

The displayed primitive `G` and the period contradiction are now present in
the packet itself.

## CONDITIONAL SUFFIX THAT SURVIVES:

The repaired packet supplies a genuine three-dimensional source
de Rham defect with explicit regular coefficients, while trace survival,
source-to-target transfer, and any source-faithful use of a target cycle remain
open. Equations (10)--(11) are valid only with their stated affine, SNC,
rationality, and class-map hypotheses.

## UNNECESSARY DEPENDENCIES:

No explicit algebraic intersection roots, target graph, trace nonvanishing,
or reconstruction of Kulikov's original 1993 proof is needed for the reviewed
cohomology calculation. The non-plane status is not used to exclude
`b_i in C[U,V]`; the packet now uses the period proof.

## NON-CLAIMS:

The packet proves no polynomial Keller nonautomorphism, no source-to-target
identification of the finite cycle, no nonzero traced class, no universal
source obstruction, and no unrestricted JC2 result. Passing the Kulikov
negative control does not show that any actual Keller source has nonzero H2.

## REOPENING CONDITION:

Reopen the global route only after computing the actual field traces (with
target poles and provenance retained) and proving a source-faithful map from
an actual target cycle/cover to the full source cohomology or end topology.
Such a map cannot be replaced by the Kulikov example or by a target graph
cycle alone.
