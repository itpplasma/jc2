# Conditional reduction of the hard nonabelian geometry to products of braid groups

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR; a reduction under two explicit conjectures, with one unconditional lemma. Not Luna-reviewed. Consumer: PLAN "hard nonabelian geometry" sector; notes 15, 16, 22.

**Correction (21 September 2026, after C/88).** Section 2's literal reduction (all irreducible curves, `m' > 1` abelian, `B_(r+1)^a x Z^b` including degenerations) is withdrawn; C/88 sections 2-3 give exact countercontrols. Section 1 stands. The scoped replacement is note 25 section 6; P remains Codex's separate open hypothesis (C/87, C/93).

## 1. Lemma (the dual-of-graph stratum lies in m' = 1)

If a polynomial curve xi -> (p, q) of Chau type (m' r, m' s), r < s coprime, has q' = (alpha xi + beta) p' with alpha != 0, then deg q = deg p + 1, so m'(s - r) = 1 and m' = 1, s = r + 1. Hence no m' > 1 component and no component with s >= r + 2 is a dual of a polynomial graph.

## 2. The reduction

Conjecture A' (note 22): an irreducible polynomial curve has nonabelian complement only if q' is a linear multiple of p' (the dual-of-graph stratum and its degenerations). Conjecture P (notes 15, 16): for an admissible union of components through O, the complement group is the direct product of the component groups with each component's meridians in its factor (fingerprint-exact for two dual-of-graph (3,4) curves, B_4 x B_4, and for a dual-of-graph plus a nodal (3,4) curve, B_4 x Z).

Under A' and P, every admissible nonproper set D (Jelonek-Chau: components of type (m'_i r, m'_i s) through O) has

    pi_1(A^2 minus D) = B_(r+1)^a x Z^b,

where a is the number of dual-of-graph components (all with m'_i = 1 and s = r + 1, by the Lemma), b the number of the other components (abelian factors), and the meridian of the i-th component lies in the i-th factor. In particular: (i) if s >= r + 2 the group is abelian and D is excluded by the abelian-complement theorem, so a Keller counterexample must have deg Q / deg P = (r+1)/r; (ii) every m' > 1 component contributes an abelian factor; (iii) the T1-T3 tests reduce to transitive actions of B_(r+1)^a x Z^b with the retained/missing labels per factor, and the product-action lemma of note 16 applies (each factor acts on the orbit space of the others with a fixed half-twist point, so every irreducible-sector obstruction descends factorwise as far as it descends to quotient actions).

## 3. Consequence for the programme

Under the two conjectures the whole hard geometry is the family { B_(r+1)^a x Z^b } with a >= 1 (a = 0 is abelian and dead), and the universal theorem for the plane is: no transitive action of B_(r+1)^a x Z^b with the Keller labels satisfies T1, T2 and T3. The a = 1, b = 0 case is the current frontier (C61 + C64 + note 20 / C70); a >= 2 and b >= 1 are the reducible cases handled by note 16 once the descent of the source conditions to factor actions is established. What is NOT covered: components with non-ordinary singularities off the sampled strata (Conjecture A' is evidence-based), and the exact product structure (fingerprint-based, with Oka-Sakamoto as the precedent).

## 4. What would refute the reduction

A certified irreducible polynomial curve with nonabelian complement and q' not a linear multiple of p' (the search `strata_curves.sage` and note 06 have found none among tacnodes, triple points, E_6, A_4, mixed cusp strata and all cusp cells with s >= r + 2), or an admissible union whose fingerprint is not that of the product of its component groups.
