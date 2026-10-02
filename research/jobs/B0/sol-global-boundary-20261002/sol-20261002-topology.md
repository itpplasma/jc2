# Actual normalization topology: integral lattice and its limit

Task 4, 2 October 2026. Author proof/narrowing; independent review required
before promotion. No historical novelty claim. No degree cutoff, restricted
ramification index, selected boundary subunion, or smooth-normalization
hypothesis is imposed. This does not establish JC2.

## Carrier and conclusion

Use R=C[P,Q] inside S=C[x,y], L=C(x,y), and let A be the full integral
closure of R in L. Write Y=Spec(A), X=Spec(S)=A², and π:Y→A² for the
actual finite normalization. Its entire missing reduced divisor is
M=Y\X, with r irreducible components. The target plane is not Y.

**Topology statement.** For every actual plane Keller map,

    π₁(Y)=0,  H₂(Y,Z)=Z^r,  H_i(Y,Z)=0 for i≥3,
    Y ≃ ∨_(i=1)^r S²,  χ(Y)=1+r,  χ_c(M)=r.             (T1)

The r=0 wedge is a point. The construction below proves the integral
torsion assertion, including singular Y, directly from the actual
point-blowup model. It does not use Poincaré duality on singular Y or
mistakenly apply the smooth Andreotti–Frankel theorem to Y.

The boundary normalization/homeomorphism assertion used to identify r
and χ_c(M) is already BUDGET §2–3. Consequently (T1) is a topology
repackaging/narrowing, not a new producer forcing the boundary to vanish.

## Exact resolved adapter and primitive-lattice proof

Read docs/agent/mathematical-contract.md;
docs/plane-boundary-and-fibers.md §4–5;
docs/normalization-boundary-budget.md §2–3; and
docs/finite-boundary-carrier.md §6. Retain their actual maps

    p:W→P²_source, q:W→P²_target,
    W°=q⁻¹(A²_target), ρ:W°→Y.

Here W is obtained by finitely many point blowups over source infinity.
The entire SNC boundary B=W\X is a tree of rational curves. The support
D=Supp(q*H_target) is a connected subtree, as proved by the nef-big
intersection argument in BUDGET §2. Its complement B\D is a forest.
Each forest component has one dicritical root; that root in W° is A¹.
Every other curve of that forest is a complete P¹ contracted by ρ.
No root is omitted. Put k equal to the number of these contracted curves.
Thus |B\D|=r+k.

The following integral point matters. All strict transforms of the
components of B, including the source line, form a Z-basis of H₂(W,Z).
Indeed the total pullback of the source line and the total transforms of
successive exceptional curves give the usual unimodular blowup basis;
passing to strict transforms is triangular with diagonal entries one.
The intersection form is unimodular, with signature (1,b₂(W)−1).
Therefore the classes of D form a primitive sublattice, and restriction

    H²(W,Z) → H²(D,Z)=Z^|D|

is surjective: unimodularity identifies H²(W,Z) with the dual of H₂(W,Z),
and an arbitrary functional on a subset of an integral basis extends to
the whole basis. The graph of D is a tree, so H¹(D,Z)=0. Also
H¹(W,Z)=H³(W,Z)=0 and both W,D are connected.

Poincaré–Lefschetz duality applies to the smooth W°:

    H_i(W°,Z)=H_c^(4−i)(W°,Z)=H^(4−i)(W,D;Z).

The cohomology sequence of (W,D) now gives

    H₁(W°)=H₃(W°)=H₄(W°)=0,
    H₂(W°) ≅ ker[H²(W)→H²(D)] ≅ Z^(r+k).              (T2)

Under compact-W duality the inclusion H₂(W°)→H₂(W) identifies this
kernel with the integral intersection-orthogonal complement of D.
This identification is compatible with compact curves and their
intersection pairings.

Let E be the union of the k contracted complete curves. Its connected
components are rational trees. Each is a complete connected ρ-fiber;
the remaining fibers are points. Hence E has H₁(E)=0 and H₂(E)=Z^k.
Each class [E_j] belongs to the kernel in (T2), because E_j is disjoint
from D. These classes are a subset of the SAME integral boundary basis
of H₂(W). In particular their inclusion into H₂(W°) is injective and
primitive. For a direct torsion audit,

    H₂(W°)/< [E_j] > ↪ H₂(W)/< [E_j] >,

and the group on the right is free. The group on the left is therefore
torsion-free, of rank r.

The proper surjection ρ identifies Y topologically with W° after
collapsing each connected component of E to a separate point. Proper
maps here are closed quotient maps. Compatible algebraic triangulations
make the subspaces cofibrations. Apply the homology sequences of
(W°,E) and (Y,ρ(E)); the relative groups agree. They give

    H₂(Y)=H₂(W°)/H₂(E)=Z^r,  H_i(Y)=0 for i≥3.         (T3)

This argument preserves every singular contraction fiber; it does not
replace Y by a resolution when reporting its homology.

For the fundamental group, any loop in smooth W° can be perturbed away
from the divisor W°\X; its singular strata have higher real codimension.
Thus π₁(X)→π₁(W°) is surjective, and π₁(W°)=0. Collapsing the connected
trees E preserves this conclusion by van Kampen/cofibration, so
π₁(Y)=0. Choose r sphere maps representing a basis of H₂(Y) by
Hurewicz. Their wedge map is a homology equivalence between simply
connected CW spaces and hence a homotopy equivalence. This proves (T1).

Finally BUDGET §3 already proves that the M_i are disjoint and that
A¹→M_i is finite bijective, hence a homeomorphism of complex points.
Therefore χ_c(M)=r independently of an inference from χ(Y). Algebraic
Euler characteristic agrees with compactly supported Euler
characteristic, and additivity gives χ(Y)=χ(X)+χ_c(M)=1+r.

## Exact singular correction after the existing endpoint-pair input

For this section only, use the actual-source endpoint conclusions in
docs/ramification-controls-normalization-singularities.md, Theorem QS:
each M_i is a smooth A¹, and each contains at most one singular point of
Y. A singular point has cyclic quotient pair

    (C²,{u=0})/μ_n, (u,v)↦(ζu,ζ^qv),
    gcd(n,q)=1, 1<n<e_i, q≡−e_i mod n.                (QS)

These are stated repository author results with the review status of
their source; this section does not independently establish QS. Let
s=|Sing(Y)|. Put n_i=n at that point, and n_i=1 on nonsingular M_i.
Set Y°=Y_reg and M°=M∩Y°.

The smooth divisor M° consists of r copies of A¹, with one puncture on
exactly s of them. Excision and the oriented real-rank-two Thom
isomorphism for the pair (Y°,X) give

    H₂(Y°)=Z^r, H₃(Y°)=Z^s, H₁(Y°)=0,
    H²(Y°,Z)=⊕_i Z δ_i,
    δ_i=c₁(O_(Y°)(M_i∩Y°)).                           (T4)

The same loop-avoidance argument makes π₁(Y°)=0. Noncompactness of
M° does not change the ordinary relative Thom groups:
H_j(Y°,X)=H_(j−2)(M°).

The link at a singular point is a lens space with
H₁=Z/n, H₂=0, H₃=Z. Attach its cone to Y°. The relative homology and
cohomology sequences, together with (T1), give the exact integral
corrections

    0→H₂(Y°)→H₂(Y)→⊕_(z singular) Z/n_z→0,           (T5)
    0→H²(Y)→⊕_i Z δ_i→⊕_(z singular) Z/n_z→0.        (T6)

In (T6), δ_i maps to a generator of Z/n_i at its singular point and
to zero at every other point. Indeed the divisor u=0 has a faithful
normal character in (QS); its line bundle on the punctured quotient
represents a generator of the lens-space H². Reversing a generator
changes only a unit in Z/n. Consequently

    image[H²(Y)→H²(Y°)]=⊕_i n_i Z δ_i.               (T7)

The homology inclusion in (T5) has Smith factors n_i. Both its source
and its target are free of rank r; the finite quotient is NOT torsion
in H₂(Y). Confusing those statements would incorrectly eliminate the
allowed normalization singularities.

The existing free class group identifies Cl(Y)=⊕Z[M_i], and the
Cartier subgroup under (QS) is

    Pic(Y)=⊕_i n_i Z[M_i] ⊂ Cl(Y).                    (T8)

The c₁ map identifies this subgroup with H²(Y), compatibly with (T7).
To check (T8), the only Cartier obstructions are at the finite singular
points; the local cyclic class group has order n_i, and [M_i] generates
it. A divisor n_i M_i is locally Cartier there and smooth points impose
no condition. The divisor classes on Y° map by c₁ isomorphically to
H²(Y°) using (T4), so there is no topologically invisible kernel here.

For K_Y=Σ(e_i−1)[M_i], its restriction has

    c₁(K_(Y°))=Σ(e_i−1)δ_i.                            (T9)

Thus K_Y is Cartier precisely when n_i divides e_i−1 for every i. Its
global Cartier index is lcm_i[n_i/gcd(n_i,e_i−1)]. Cartierness, or
finite Cartier index, does NOT say that K_Y is torsion in Cl(Y).
The normalizer topology supplies no reason for the integers e_i−1
in (T9) to vanish.

## Falsifier, gain, and first unsupported bridge

The shared control in sol-20261002-units.md, equation (6), already
provides a smooth affine rational surface Y_1 containing the actual
open A², with one missing smooth A¹ and

    Cl(Y_1)=Z[M], K_(Y_1)=[M]≠0.

Apply the smooth case of (T1)–(T4) to that surface: π₁(Y_1)=0,
H₂(Y_1)=Z, Y_1≃S², and c₁(K_(Y_1)) is the generator. It therefore
falsifies the proposed bridge from simple connectivity, affine
two-dimensional homotopy type, free H₂, disjoint A¹ boundary, and
free Cl to canonical torsion. This is the SAME shared affine
modification control, not another new example. It does not have the
required coupled constant-J Keller map; its function-field/finite-map
uses must retain that failure.

**Gain:** a uniform integral topology calculation on the actual full
normalization, with a primitive-lattice proof and an explicit finite
singularity quotient. No new all-boundary vanishing producer is obtained.
**First unsupported bridge:** force the actual canonical class (T9) to
vanish from the joint finite normalization and polynomial Keller data.
Topology alone does not provide that implication. Under the existing
Theorem K, torsion of K_Y would finish inversion, but it remains the
missing hypothesis. No conditional row8c rerun was performed.

Literature check: literature/ contains no Hamm/Goresky–MacPherson
source. Web searches located the affine-CW theorem, including its
singular-space distinction, but that theorem is not an input above;
the resolved integral proof replaces it. No external literature theorem
is promoted, and no historical priority is asserted.
