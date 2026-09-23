# Nodal same-prime transport: the weighted fibre is a three-cycle

23 September 2026. AUTHOR-PROOF; independent review pending.
Owner: row8c_nodal_same_cycle_low. Base cfc6e0915d2db4322cc1991bc7ce360f79e82db5.

## Exact statement and limitation

Let pi:Y->A² be an actual plane Keller finite normalizer. Let C be a
component of the complete nonproper divisor D with polynomial normalization
of coordinate degrees (2,3), an ordinary node and no cusp. Assume no other
component of D contains that node. Fix one missing prime M above C with
residue degree one and normal index e=3. Use the positive weighted (2,3)
fibre h on C's peripheral torus at infinity, not an arbitrary full-link
JSJ fibre. Then, on the same three-sheet meridian cluster S_M,

    rho(h)|S_M = rho(m)|S_M,

where m is the positive normal meridian. Thus h has order three on this
cluster. More generally the calculation is rho(h)|S_M=rho(m)^4|S_M
for any normal index e under the same source assumptions.

This is a conditional actual-source transport theorem. It constructs no
Keller pair with nonempty D. In particular it is not a counterexample to
JC2 or proof that the nodal source hypotheses are realizable. It blocks
extending the cusp proof's *transport conclusion* to nodes: the correct
framing and local factors force o=3 here, not o=1. Any separate argument
excluding the source itself remains possible. The consumer is the nodal
attachment of the separated row-8c (N)/(1,9) leaf: this test supplies no
contradiction with its e=o=3 data.

## Dossier and information beyond controls

The precise comparison is
research/autonomous-20260923/row8c-missing-cycle-transport-low/proof.md
and its review-luna/review.md (committed
C_20260923_ROW8C_E3_CUSP_INFINITY_TRANSPORT).
Its actual-source cluster selection and local completion argument are
reused, not its cusp-centre calculation. Missing primes are disjoint A¹
curves, and pi is etale off them. The same-M tube is the extra information
beyond an anonymous peripheral action. The Fable-B crossing control
research/autonomous-20260923/row8c-fable-b-route-control-low/proof.md
only prohibits transporting arbitrary retained sheets across omitted
components; it does not prohibit filling those components for the local
cover selected by the same M. C/285's arbitrary-conjugation defect is
avoided by one frame and one connector system.

The first checkpoint was the framing. The proposed correction +2 is
incorrect: it is +4. The difference matters even though both give an
order-three action at e=3.

## 1. Normal form and a genuine thin tube

After an affine parameter and target change, an immersed polynomial
normalization of degrees (2,3) has the form (t²,t³+a t), with a nonzero.
Indeed complete the square in its first coordinate, subtract its quadratic
and constant terms from the second, and rescale. The a=0 case is the cusp.
Rescale the nonzero a to -3. Thus use

    gamma(t)=(t²,t³-3t),    f(x,y)=y²-x(x-3)².

Its two node preimages are t=±sqrt(3). Its derivative never vanishes.
Use the global polynomial normal vector and tube

    n(t)=(1/3,t/2),    Phi(t,z)=gamma(t)+z n(t).

One has det(gamma',n)=1, but det D Phi=1-z/6. The local tube therefore
exists at every core point, including both individual node branches;
no global embedded tube across the two node labels is asserted.
Remove small discs around the node preimages and all preimages of
C∩(D\C). On the remaining compact planar domain inside a large circle,
gamma is an embedding. Compactness and the inverse function theorem give
an embedded sufficiently thin normal disc tube there. Shrink its radius
to avoid D\C and the other branch near each deleted disc. A fixed positive
z section, sufficiently small on each compact part and extended with
positive varying radius on connectors, defines the longitude lambda_R
and every whisker without normal rotations. Positive meridians transport
with their complex orientation.

Crucially, z=epsilon R² exp(2i theta) is NOT justified as a path in this
thin tube: it can cross its critical locus z=6. We use linking numbers
to identify the peripheral slope instead of such a path.

## 2. Every deleted-base loop fixes the selected cluster

Away from the deleted points, M->C^nu is an isomorphism. Its nearby e
sheets therefore define the same cluster S_M throughout the tube. Finiteness
and disjointness of missing primes separate this cluster from all others.

At an ordinary crossing with another component, choose q on M above the
smooth C branch. In a small source neighbourhood of q the only possible
ramification divisor is M, because all other points belong to the etale
Keller source. The connected finite local component over a small target
bidisc is unramified outside this one smooth image branch. A connected
cover of its complement has cyclic monodromy; normal completion is
(s,w)->(s,w^e). Hence a base loop about the deleted crossing, in the
nonrotating normal frame, fixes S_M. Its spanning section may cross other
components of D, which are harmless for this selected local cover.

Exactly the same argument applies separately at the two node preimages.
They give distinct points q+ and q- on M since its residue degree is one.
Choose disjoint source neighbourhoods. At q+ the image of the germ of M
is the first smooth node branch; the *other* node branch has no ramification
divisor in this local component. The cover completes cyclically over
that other branch. The roles reverse at q-. The polynomial frame extends
nonsingularly over each preimage disc. A sufficiently small positive
section is disjoint from its own branch and spans the base boundary loop
in the complement of that branch. It may meet the opposite branch;
the local e-cover extends there, so the restricted monodromy is trivial.
This does not identify the two disjoint local clusters at the node by an
arbitrary relabelling; each is transported by its own specified tube path
back to the fixed outer S_M.

The outer boundary of the punctured parameter disc is the product of
these whiskered deleted-disc boundaries. Each factor acts trivially on
S_M. Therefore rho(lambda_R)|S_M=identity. The normal circle bundle in
this frame is a product, so there are no extra meridian factors in this
base-disc relation.

## 3. Peripheral slope by two independent integer coordinates

Choose R large. The knot of C at infinity is the positive (2,3) torus
knot: the lower -3t term is a small perturbation in the weighted end and
can be deformed to zero there. The marked positive weighted regular
fibre h has longitudinal degree one and linking number 2*3=6 with C.
For an explicit check, represent it in the homogeneous limit by
x=R² exp(2i theta), y=(1+epsilon)R³ exp(3i theta), epsilon>0 small.
Then f has leading term ((1+epsilon)²-1)R^6 exp(6i theta);
its lower terms are 6R^4 exp(4i theta)-9R² exp(2i theta).
For sufficiently large R the leading term dominates, so its winding is
six. The end isotopy identifies this regular parallel fibre with the
marked peripheral class h. It runs once along the knot; no multiple
longitudinal covering is introduced.

The thin-tube section has the exact identity

 f(Phi(t,z)) = z[(1-z/12)t² - 3 + (2/3)z - z²/27].

Take fixed real 0<z=delta<1, as small as necessary for the outer compact
tube. On t=R exp(i theta), R sufficiently large, the t² term dominates
the constant term. Thus lk(lambda_R,C)=wind(f(Phi))=2. The positive
meridian m has longitudinal degree zero and linking one, whereas
lambda_R has longitudinal degree one. These two integer coordinates
identify peripheral classes uniquely: if h=lambda_R m^k, its linking
number is 2+k. Consequently

    h=lambda_R m^4.

This is an equality on the peripheral torus for C alone. Other components
may affect the class of a representative moved through their complement.
For its use in the full D complement, take the representative of h on
the thin peripheral torus of C, which is disjoint from the other link
components. The marking in the statement is exactly this knot-peripheral
weighted slope. No claim identifies it with a differently marked full-link
Seifert fibre. All exponents use positive complex orientations.

Combining the trivial longitude action with this equality gives
rho(h)|S_M=rho(m)^4|S_M. At e=3 this equals rho(m)|S_M and is a 3-cycle.
If a connected adjacent Seifert piece has this exact target fibre marking,
centrality and transitivity propagate the cycle length, giving o=3.

## 4. Limits and review checkpoints

The argument requires the actual same-prime local cover, global degree
(2,3) normal form, and exact knot-peripheral weighted marking. It does
not prove a global nodal component exists in any noninvertible Keller
pair, and cannot retire independent global generation or budget routes.
It does not imply trivial local node monodromy on all sheets. Its new
result is the restricted fibre calculation, including both node factors.
The plane curve and its two-dimensional normal tube are essential;
there is no dimension-free invertibility inference affecting the 3D
control. Review should particularly test local completion at q±,
peripheral degree-one marking, and the +4 framing sign.
