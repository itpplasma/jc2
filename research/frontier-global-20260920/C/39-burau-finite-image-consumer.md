# Finite-image theorems supply projective Burau exclusions

21 September 2026. AUTHOR PROOF; independent applicability review pending.
Sol-low identified the primary theorem; the controller checked its statement,
matrix marking, and the source-Euler consumer. Base: `45c9119e`.

## Imported finite-image input

Chen, Lubotzky, and Tiep, *Finite simple characteristic quotients of the free
group of rank 2*, Comment. Math. Helv. 101 (2026), 305--344, DOI
`10.4171/CMH/600`, Theorem 4.3 and Proposition 4.4, p. 327, give Burau
specializations whose normal free-subgroup image is the full SU3 over every
finite field of size s>=4, or SL3 over every finite field of size q>=7.
The parameter is existential, not arbitrary. The unitary parameters have
norm one in the quadratic extension and fourth power different from one.
The split parameters also avoid fourth roots of unity.

Primary text: https://ems.press/content/serial-article-files/52481.
Read depth: Definition 2.7 (p. 313), Lemma 4.1 (p. 326), Theorem 4.3 and
Proposition 4.4 (p. 327). The printed generator matrices in Definition 2.7
are exactly C/35's matrices, with paper parameter q renamed t. No guessed
change of generators is required. The full proof of their finite-image
theorem has not been independently reconstructed here.

## Unitary specialization consumer

The specialized form is nondegenerate and the meridian has distinct
eigenvalues 1,1,-t. The B4 image preserves the form and contains SU3.
The latter is transitive on both projective norm types, as follows.

Any two isotropic lines can be included in hyperbolic bases; mapping these
bases gives a unitary isometry. For anisotropic lines, scale representing
vectors to the same norm and complete to orthogonal bases. Again there is
a unitary isometry. Its determinant, a norm-one scalar, can be corrected
inside the target-line stabilizer. In the anisotropic case use a scalar
isometry on an anisotropic line in its perpendicular plane. In the isotropic
case use the anisotropic line perpendicular to a hyperbolic plane containing
the target line. Such an isometry has any prescribed norm-one determinant
and fixes the target line. This proves transitivity under SU3 itself.

Therefore the two actual projective B4 orbits are the isotropic and
anisotropic loci. For every specialization supplied above with s>=4, C/37
gives Euler differences

    (s-2)(s+1)^2 > 1,
    (s^2-3)(s^2-s+1) > 1.

Both projective actions and every transitive finite refinement are excluded
from canonical-quartic Keller monodromy, conditional only on the stated
source-Euler adapter and this literature application. Vector suborbits
above either projective orbit are refinements and need no separate
transitivity theorem.

## Split specialization consumer

SL3(F_q) is transitive on projective points: send representatives of two
lines to one another by an invertible linear map, then correct its
determinant on a complementary basis vector while fixing the target line.
Thus the split specializations above have a single full projective orbit.

Its size is q^2+q+1. A meridian fixes all q+1 points of its eigenplane and
its exceptional eigenline, so its fixed count is q+2. Hence

    mu-3f = q^2-2q-5 > 1  for q>=4.

The finite-image input supplies such specializations for every prime power
q>=7. They and all transitive refinements are excluded by C/37's first
refinement lemma. This includes every nonzero-vector orbit of each supplied
specialization, regardless of whether the entire vector set is one orbit.

## Remaining universal gap

The consumer covers natural projective actions and their refinements, not
every permutation representation of the same finite classical groups.
It also does not say that every Burau parameter has the supplied full image.
Other subgroup actions, nonsemisimple or degenerate parameters, arbitrary
marked B4 representations, and other target geometries remain open.

The advance is an actual infinite family satisfying C/37's former image
hypothesis, rather than another assumed transitive unitary action. Source
Euler C/31, C/37, and this applicability argument still require independent
review before promotion. No unrestricted contradiction is claimed.
