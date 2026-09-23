# A nodal node-tangency exception to Delta-wide abelianity

Status: AUTHOR-PROOF with EXACT-COMPUTATION-SCOPED topology input; unreviewed.
Owner: r7_delta_components_astra_low. No authoritative state changed.
Base: 2acd3a8459d16680dd7132de5cc06fc106198415.

## Exact carrier and result

In the actual affine target plane put

C1: y²=x(x+1)²,
C2: (y-e)²=(x-b)(x+1+b/2)².

At b=-8/9, e=4i/27, both cubics are irreducible and nodal
(the normalization coefficients are respectively 1 and -1/3).
The complement group has a nonabelian A4 quotient. Consequently it is
not Z². This refutes extending sampled Z² to every nodal point of either
the mutual-tangency Delta curve or the C2-through-n1 Delta curve.
It does not refute constancy on their open equisingular strata.

The exact intended implication was Delta-wide abelianity -> equal
self-node meridians -> reviewed N3/Theorem A inactivity. The first
implication's antecedent fails here. This packet does not construct a
Keller map, exclude this support, or assert that the displayed quotient
satisfies actual-source OB. No inactive-decoration scope is asserted:
this is the literal two-component affine complement only. A consumer
must separately impose source-local OB and the whole-source Euler budget.
The distinctive dimension-two input is plane-curve van Kampen, not an
argument applicable to the three-dimensional normalization control.

## Why this exceptional stratum is mandatory

Write z=e² and
A=b³+b²+4z, B=b³+2b²+8z,
T=27b³+108b²+144b+64+108z.
Eliminating z gives

Res_z(A,B)=-4b³,
Res_z(A,T)=4(9b+8)²,
Res_z(B,T)=4(3b+2)(3b+8)².

Thus there are nodal simultaneous-degeneration points
(-8/9,±4i/27) and (-8/3,±4sqrt(3)/9), beyond the already reviewed
order-four point (-4/3,0). The b=-2/3 point is cuspidal and outside
the present nodal carrier. The b=0,A=B=0 pair is coincident, also outside.
At our chosen point, B is nonzero.

The failure is visible without topology software. Substitute the
normalization (x,y)=(t²,t³+t) into C2's equation:

((t³+t)-4i/27)²-(t²+8/9)(t²+5/9)²
 = -(8i/27)(t-i)²(t+i).

Both t=i and t=-i map to the C1 node (-1,0). C2 meets one
node branch with contact two and the other transversely. Thus all three
finite intersection multiplicities occur at one point, with local
three-branch type different from generic tangency and generic node passage.
No isotopy preserving the full marked embedded pair can cross this
point from either generic stratum. Its discovery is a decisive falsifier
of the proposed unstratified continuation, not failure to find a proof.

## Reproducible group certificate

The copied `zvk_gen.sage` uses Sage's interval-certified Sirocco
`fundamental_group_arrangement` on the exact QQbar polynomials, affine
(projective=False), with x-projection. There is no parameter search or
floating-point tolerance in our specification. Coefficients are in Q(i),
variables x,y, denominators divide powers of 3. Run, each under 120 seconds:

```
timeout 120 sage zvk_gen.sage '-8/9' '4*I/27' '0'
timeout 120 sage zvk_gen.sage '-8/9' '4*I/27' '1/5'
python3 check.py
```

The first output, retained in `node-tangent-correct.log`, is the literal
presentation with a=x0,b=x1:

<a,b | a^-1 b a² b^-1 a^-1,
         (a b a^-1 b^-1)²,
         b a b^-3 a^-1 b²>.

These are equivalent to [a²,b]=1, [a,b]²=1, [a,b³]=1.
The marked meridians returned for C1 and C2 are respectively
{b} and {a,b^-2 a b²}. Marked self-node branch connectors were NOT
reconstructed; these lists alone must not be used as such connectors.

Set a=(12)(34), b=(123). All three literal relators are the identity;
a and b generate A4 and do not commute. The independent `check.py`
evaluates the literal words by direct permutation composition and
constructs the generated closure, obtaining order 12. It uses neither
GAP nor a copied group characterization. As a deliberate mutation
control it adds the abelian commutator relation, which fails. Thus the
certified presentation implies the claimed nonabelian quotient.

The genuine shear x=X-y/5 independently returns relators equivalent
to these same three relations (`node-tangent-shear.log`). It is a second
projection through the same Sirocco engine, not a fully independent
topology implementation. Its returned meridian dictionary includes an
extra key; we do not interpret that dictionary or use it for source
markings. The unsheared presentation suffices for the quotient claim.

For calibration, the deliberately off-locus point (-8/9,4/27) returns
Z² (`node-tangent.log`). The second exceptional point was also run
(`node-tangent-second.log`), but no theorem about it is needed here.

## Remaining work and review boundary

The three generic open Delta strata may still have Z² throughout.
They require their own exact parameter loci, certified samples, and
uniform marked isotopy arguments. The special node-tangent points must
be handled separately, probably with marked OB as for O4. Nothing here
retires that actual-source strategy or promotes the whole-component
sample computations. Fresh review should check both the exact embedded
contact identity and the Sirocco-to-presentation trust boundary before
promoting the nonabelian-complement claim.
