# Based nodal monodromy for the m=9 cubic pencil

24 September 2026. **TARGET-LEVEL THEOREM / SOURCE ADAPTER OPEN.** The two
finite nodal fibres have adjacent Picard–Lefschetz vanishing cycles. Their
based twists satisfy the braid relation in the mapping class action on one
common punctured cubic fibre. The corresponding base meridians remain free.
The presentation does not, from the reviewed facts, become a relation among
the sheet permutations of the actual Keller source cover, and it does not
distinguish the retained-prime cases \(B_0=B_1\) and \(B_0\ne B_1\).

## Frozen frontier and exact pencil

Use the reviewed common target frame
\[
 H=y^2-\lambda^2x(x-a)^2,\qquad
 \kappa=4\lambda^2a^3/27\ne0,
\]
where \(a,\lambda\in\mathbb C^*\). The critical points are
\((a,0),(a/3,0)\), with values \(0,-\kappa\). Both critical fibres are
irreducible nodal cubics; all other finite projective cubic fibres are
smooth genus-one curves and have the common smooth point at infinity.
These pencil facts and the scope of the target-curve control are proved and
reviewed in `row8c-m9-endpoint/subclaim-pencil/`.

Set
\[
 u=x/a,\qquad v=y/(\lambda a^{3/2}),\qquad
 \tau=H/(\lambda^2a^3).
\]
Choose either square root in \(a^{3/2}\). Then
\[
 \tau=v^2-u(u-1)^2,
\]
and the nodal values are \(0\) and \(-4/27\). Take
\(\tau_*=-2/27\). The finite branch points of the smooth fibre are
\[
 r_1=\frac23-\frac1{\sqrt3},\qquad r_2=\frac23,\qquad
 r_3=\frac23+\frac1{\sqrt3}.
\]
The real access interval from \(\tau_*\) to \(0\) collapses
\([r_2,r_3]\); the interval to \(-4/27\) collapses \([r_1,r_2]\).
Their lifts to the double-cover elliptic fibre are vanishing cycles
\(\delta_0,\delta_-\) meeting once. Orient them so
\(\langle\delta_0,\delta_-\rangle=1\). This fixes one based connector
frame for both nodal events.

## Common target-complement presentation

Let
\[
 B=\mathbb C\setminus\{0,-4/27\},\qquad D=\tau^{-1}(B).
\]
The projective family of cubic fibres over \(B\) is proper and smooth. Its
common point at infinity is a section. Removing that section gives the
locally trivial bundle \(D\to B\), whose fibre \(F\) is a once-punctured
genus-one curve. Thus \(\pi_1(F)=F(a,b)\) and
\(\pi_1(B)=F(\gamma_0,\gamma_-)\). The fibre sequence is injective on
\(\pi_1(F)\), since \(\pi_2(B)=0\); the extension splits because the
quotient is free. Choose lifts \(\gamma_0,\gamma_-\) using the access
intervals above and a boundary framing at infinity.

With the right-twist convention fixed by the oriented vanishing cycles, the
induced based automorphisms of the punctured-fibre group can be written
\[
 \begin{array}{ll}
 \phi_0(a)=a,&\phi_0(b)=ba^{-1},\\
 \phi_-(a)=ab,&\phi_-(b)=b.
 \end{array}
\]
They preserve the boundary commutator \([a,b]=aba^{-1}b^{-1}\), and direct
substitution gives
\[
 \phi_0\phi_-\phi_0=\phi_-\phi_0\phi_-.
\]
On \(H_1(F;\mathbb Z)\), the matrices in the ordered basis
\((\delta_0,\delta_-)\) are
\[
 T_0=\begin{pmatrix}1&-1\\0&1\end{pmatrix},\qquad
 T_-=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
 T_0T_-T_0=T_-T_0T_-.
\]
These are the common-frame joint constraint: adjacent-cycle twists satisfy
the braid relation. There is no relation \(\gamma_0\gamma_-\gamma_0=
\gamma_-\gamma_0\gamma_-\) in the base group; \(\gamma_0,\gamma_-\) are
free generators. Accordingly a complete semidirect presentation of the
target open, after the chosen splitting, is
\[
\left\langle a,b,\gamma_0,\gamma_-\ \middle|\
\begin{array}{l}
 \gamma_0a\gamma_0^{-1}=a,\quad
 \gamma_0b\gamma_0^{-1}=ba^{-1},\\
 \gamma_-a\gamma_-^{-1}=ab,\quad
 \gamma_-b\gamma_-^{-1}=b
\end{array}\right\rangle.
\]
Changing the connector frame changes these formulas by the corresponding
based Artin/Hurwitz transport; an unbased vanishing-cycle graph alone does
not specify them.

## What this says about a labelled cover

For a finite étale cover of this particular \(D\), a sheet action
\(\rho_D:\pi_1(D)\to S_\mu\) satisfies the displayed conjugation
relations. The braid relation is an equality between automorphisms of the
fibre group. It is not an equation between the two sheet permutations
\(\rho_D(\gamma_0),\rho_D(\gamma_-)\). In fact, taking
\(\rho_D(a)=\rho_D(b)=1\) lets any chosen pair of base-meridian
permutations define an action of the semidirect presentation. The
Riemann–Hurwitz-compatible degree-three residue map
\[
 q(z)=\alpha_0+(\alpha_1-\alpha_0)\frac{z^3}{z^3+1}
\]
is a same-prime curve control: it has index three at both distinct marked
values, with the two local 3-cycles on the same three labels (their
orientations depend on the based paths). This is compatible with the
target-level braid action. It is only a curve/cover control, not the
reviewed Keller source.

The actual source carrier is different. Its finite étale cover is over
\[
 U=\mathbb A^2\setminus S,
\]
where \(S\) is the complete nonproper-value set, and not over \(D\). In
particular \(S\) also contains \(\Gamma_3\), on which \(H\) is
nonconstant, as well as any other active components. The natural inclusion
\(j:U\hookrightarrow D\) forgets these deleted curves. A representation
\(\rho_U:\pi_1(U)\to S_\mu\) need not factor through \(j_*\); a null
homotopy in \(D\) may pass through \(S\setminus(\Gamma_0\cup\Gamma_1)\).
No reviewed result supplies the complete based presentation of
\(\pi_1(U)\), the based inclusion of the two access corridors into that
presentation, or the image of its regular-fibre subgroup on the same
labelled sheets. The pencil review explicitly leaves the source-divisor
and based-monodromy correspondence open.

## Test of the retained-prime alternatives

At the two marked simple-root points the reviewed adapter gives, on one
actual unchanged normalizer,
\[
 (\epsilon_{B_i},I(B_i,M_i),e_{b_i},T,\rho,\beta)=(1,1,3,0,2,0),
 \qquad \delta_{B_i}\ge3.
\]
Each \(B_i\) is retained. The two primes may coincide or differ. For
\(B_0=B_1\), the two marked index-three points consume four units of
\(2g_B-2+2\delta_B\). For (B_0\ne B_1\), they consume two units on
each residue curve. Both inequalities are compatible for \(\delta\ge3\);
the complete RH and finite-sheet sums leave the other terms explicit and
unbounded.

The based pencil presentation adds no reviewed identification between its
base meridians and the marked residue 3-cycles on the \(B_i\). It therefore
proves neither \(B_0=B_1\) nor \(B_0\ne B_1\), and excludes neither
assignment. The old paired-incidence tree proof excludes one \(B\) carrying
both marks only when \(B\subset Y\setminus X\); the retained adapter puts
the marked \(B_i\) in \(X\), so that boundary-tree argument is inapplicable.

## Hostile controls and exact first gap

The based van Kampen audit for G18 records the relevant failure mode: braid
transport acts on based meridian words by Artin automorphisms; a cycle or
transposition graph does not recover the based relators. The reviewed
two-curve polynomial-jet control also realizes both retained restrictions
and any fixed finite-order Jacobian congruence without an exact Keller
source. The same-normalizer Kummer control, on a different target pair, realizes a connected local cover,
two index-three primes, and the full local Jacobian order while allowing
nodal image curves to meet. These controls are not a full-plane source for
this pencil; they prevent upgrading local cycle data, finite jets, or
abstract covers into that claim.

**First missing bridge.** Freeze the complete actual \(S\) in the same
\((P,Q)\) frame, its intersections with the pencil fibres, the source
complement \(U\), and based access paths from one basepoint to both marked
nodal fibres. Then prove either (i) the explicit Artin/van Kampen relators
from the common-fibre presentation survive as relators in \(\pi_1(U)\),
with the regular-fibre generators represented on the actual source cover,
or (ii) the actual monodromy representation factors through the relevant
based inclusion. Finally identify each marked residue 3-cycle with its
actual labelled sheet orbit along the same \(B_i\). Without all three
steps, the PL braid relation cannot be read as a permutation constraint on
the actual source cover.

**Mode / result:** DISCOVER + FALSIFY / target-level based presentation proved;
source transfer unproved.

**Established:** exact pencil; common based vanishing arcs; adjacent
vanishing cycles; braid action on one punctured-fibre group; reviewed local
retained-prime data and RH alternatives.

**First gap:** the based inclusion and complete van Kampen presentation of
the actual source complement, plus the source-sheet adapter for the marked
residue cycles.

**Non-claims:** no source-cover permutation relation; no distinction or
exclusion of \(B_0=B_1\) versus \(B_0\ne B_1\); no construction of an
actual Keller source or counterexample; no m=9 or JC2 conclusion.
