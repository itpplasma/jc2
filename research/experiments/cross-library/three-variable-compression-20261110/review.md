# Independent review of the three-variable compression packet

Object: `result.md` and `check.py` in this directory, working tree on base
`52c595df5`. Background read: `docs/control-normalization.md` (Theorem C),
`docs/all-affine-target-sections.md` (Theorem AS), library row B13 with its
source record. Reviewer scripts, each with a `.log`: `review_section1.py`,
`review_theorem1.py`, `review_prop2.py` (sympy), `review_sections.sing`
(Singular), `review_engine2.mpl` (Maple). A replay of `check.py` reproduces
`check.log` (13/13). Reviewer: fresh agent (claude-fable-5-2), 2026-11-10,
without the author's context. Notation as in `result.md`; in addition e is
the T^2-coefficient of the cubic, equal to -2 in the affine chart.

## Verdict: REPAIR. Both results hold; eight repairs of text are required

```text
AUDIT KIND: proof                      VERDICT: REPAIR
REVIEWED SCOPE: sections 1-3; wording of verdict, BEFORE/AFTER, sections 4-6
FIRST BAD BRIDGE: Theorem 1, step (a), affine case: the stated reason for
  the contradiction is not one. R3 is the exact replacement. No other
  inference fails; R4 adds a missing proof, R5 corrects a bound.
FALSE STATEMENTS OUTSIDE THE PROOFS: header (R7), verdict (3) (R1), n=3
  paragraph (R2), "only in (d)" (R6). BEFORE/AFTER is incomplete (R8).
EVIDENCE: sections A-D, with the exact instances named there
CONDITIONAL SUFFIX THAT SURVIVES: everything. Theorem 1 and Proposition 2
  keep their hypotheses; R1 restores in the verdict the independence
  hypothesis that Proposition 2 already has.
UNNECESSARY DEPENDENCIES: step (e) for d!=3 (last section but one)
NON-CLAIMS: novelty outside this repository; Proposition 2 with dependent
  coefficients; Theorems C and AS beyond the identities used
REOPENING CONDITION: none needed
```

- R1. Verdict (3) is false as written. The product of the three-variable map
with the identity of C^(n-3) is a Keller map of C^n, n>=4, with the same
generator t, mu=3 and a degree-one relation whose coefficient at the new
coordinates is zero (`review_prop2.py`). Replace item (3) by: "(3) In every
dimension n the nondegenerate class (coefficients g_0..g_n linearly independent
over C) is rigid: it forces mu=3 and n=3 (Proposition 2). With dependent
coefficients this fails: the product of the three-variable map with an identity
has the same generator in every n>=4. So the nondegenerate mechanism exists in
exactly one dimension and degree." Append to the last bullet of section 5:
"For n>=4 that case is nonempty (product with an identity)."
- R2. Section 3, last paragraph. An osculating plane contains a tangent line
too, but then H contains a whole fibre and chi=0. Replace "that contains a
tangent line" by "that contains a tangent line and is not an osculating plane".
- R3. Step (a), affine case. "then t would generate a field of transcendence
degree one" is no contradiction, since t always does. Replace the text from
"A product of linear forms" to "Contradiction." by: "J(P,Q) is a nonzero
constant, so J_hom(u,v) is one, and so is each of its 2d-2>=2 linear factors
alpha u+beta v. Then alpha du+beta dv=0, hence J(u,v)=0 and J(P,Q)=0.
Contradiction." This covers repeated factors; one factor already suffices.
- R4. Step (a), case at infinity. The lemma is stated correctly but neither
proved nor cited. Add after "polynomials r1 of degree d and t1": "(Proof.
Write t=u/v and r=A/B in lowest terms, with binary forms A,B of degree d. As
above A(u,v) and B(u,v) are coprime, so B(u,v) is a nonzero constant, and so
is each of the d linear factors of B. Two non-proportional factors would make
u, v and l constant. Hence B is a constant times the d-th power of one linear
form lambda, and lambda(u,v)=c' in C*. Choose a linear form lambda'
independent of lambda. Then t1=lambda'(u,v)/c' is a polynomial, t1=m(t) for
the Moebius map m(T)=lambda'(T,1)/lambda(T,1), and r1=r o m^-1 has its only
pole at infinity, so it is a polynomial of degree d.)" The lemma is standard
in the literature on decomposition of polynomials; no reference was verified.
- R5. Step (e). A ramification index can equal d. Replace "Each ramification
index is at most d-1<2d-2" by "A point of ramification index e<=d is a zero of
the Wronskian of multiplicity e-1<=d-1<2d-2".
- R6. "What the proof uses". Replace "The Keller condition enters only in (d),
through S_D in T." by "The Jacobian condition enters in (a), in (b) through
quasi-finiteness of F, which the open immersion needs, and in (d) through S_D
in T." Example for (b): (x,y) -> (-(g0(y)+xy^2), xy) with t=y has a linear
generator and contracts the line y=0 (checked in `review_theorem1.py`).
- R7. Header. On x=0 Theorem AS does give a plane Keller map, of degree one.
Replace "yields a plane Keller map" by "yields a plane Keller map of degree
greater than one".
- R8. BEFORE/AFTER. Replace the first sentence by: "Shown empty: hypothetical
noninvertible Keller sources that have a field generator of degree one in
(P,Q). For the nondegenerate part this adds no exclusion beyond the library:
once steps (b)-(d) are available it follows from row B13 with Abhyankar-Moh.
The degenerate part (a) is elementary."

## A. Section 1: all statements hold

Computed (`review_section1.py`, 26/26; first items also in Maple): J=-2; the
three points of Theorem C have one image; g(t)=0 and g'(t)=2/x with numerators
cleared; the discriminant equals (C2) and, on the plane at infinity e=0,
-4c(b^3+27a^2c), whose cubic factor is singular only at [0:0:1], a cusp.

Injectivity and image. With g'=3c tau^2-4tau+b the map
Psi(b,c,tau)=(2/g', tau-g'/2, (5g'^2-6tau g')/4-c g'^3/8) is a two-sided
inverse of (x,y,z) -> (b,c,t) on x!=0 (exact identities both ways), and
a=(c tau^3-2tau^2+b tau)/2 on its image. Hence each surface {t=tau} is mapped
bijectively, with regular inverse, onto Pi_tau minus the double-root line.
x=0 -> c=0 is (y,z) -> (z+4y^2,y) with inverse (b,a-4b^2). A root at infinity
is always simple in the chart, so the source is Z minus (H union R); the
bijection is a morphism of smooth varieties, hence an isomorphism.

Twisted cubic (by hand, determinants computed). The osculating plane at
(T-tau)^3 is the cubics vanishing at tau; the tangent line is the cubics
(T-tau)^2(alpha T+beta), so the developable is the discriminant surface.
There e=beta-2 tau alpha is not identically zero, while the tangent line at
infinity {c=e=0} lies in the plane e=0, which is not osculating. The fibre
lines of H and R coincide only at infinity.

## B. Theorem 1: every step reconstructed; valid after R3-R5

Definition, d=mu: correct. Degree one in (P,Q) with content one gives
irreducibility in C[T][P,Q]; the T-degree is max deg g_i because 1,P,Q are
independent over C; Gauss's lemma makes the relation the minimal polynomial.

- (a) The case distinction is complete: a span of dimension one would force
all g_i constant, so the common point is unique. Affine case: coprimality of
G1(u,v), G2(u,v) by the resultant argument, P=-kG2(u,v), Q=kG1(u,v), "k
divides J(P,Q)" and J(P,Q)=k^2 J_hom(u,v) J(u,v) are correct (computed for
d=2,3,4 with random u,v,k); the last inference needs R3. Case at infinity:
valid with R4, and r1'(t1)=0 is a nonempty curve. Non-Keller examples:
P=-y g2(x), Q=y g1(x) fails only at "k constant"; l=r1(t1) only at J(l,.)!=0.
- (b) Z is smooth and a P^1-bundle as soon as the G_i have no common zero
(gcd one, maximal degree d), without independence. Independence is exactly
what makes every fibre of pi finite; pi is proper, hence finite, of degree d.
The function field is C(P,Q)[T]/(relation). The smooth pi^-1(C^2) is finite
over the plane, hence the normalization. C^2 -> Spec A is birational and
quasi-finite (F is etale) with normal target, hence an open immersion.
- (c) Correct: the complement of a dense affine open subset has pure
codimension one, and on the smooth projective surface Z the sequence 0 ->
O(U)*/C* -> (free group on the components of T) -> Pic(Z) -> Pic(U) -> 0
gives the basis statement.
- (d) The formula was recomputed for generic g_i of degree 2,3,4 in the charts
(tau,Q), (tau,P) and at infinity of the lines (sympy; d=4 also in Maple).
W(g1,g2) is nonzero by independence, so the horizontal ramification is one
section S_D, finite on the generic fibre, hence different from S_inf. Valid.
- (e) Correct with R5. The homogeneous Wronskian restricts to +-W in both
charts of P^1, and the chart with P and Q exchanged covers g1=0. Two sections
meet a fibre at most once and chi(Z)=4, so chi(U)=N. G1,G2 have no common
zero by (d), so deg(delta)=d, and Riemann-Hurwitz gives N>=2. Independent
control: S_inf~H and S_D~H+(d-2)F give S_inf.S_D=2d-2.

Tests (`review_theorem1.py`, 32/32; `review_sections.sing`).
- Automorphisms: mu=1 forces d=1; the three g_i are then dependent and J_hom
  has degree 0, so no step excludes them (degrees 12 and 35 checked).
- Non-Keller polynomial map (t,Q) -> (-Qt-g0(t),Q): (b) and (c) hold, chi=1,
  S_D lies in the source; the proof stops at (d), as the packet says.
- Etale map from a surface other than the plane: a generic plane section of
  the three-variable map satisfies (a)-(d) with T=S_inf union S_D, and the
  count gives chi=N=4. Singular confirms chi=4 independently by projection to
  (x,y) (three base points) for 9a-7b-12c=1, a+2b+3c=5 and 2a-b+c=3, and
  chi=2=N for b=1. There the proof fails only at chi(C^2)=1. On b=0 a fibre
  lies in the ramification and chi=1=N-1, the case that (d) excludes.
- No counterexample to the theorem was found.

## C. Proposition 2: valid as stated; R2 for the paragraph on n=3

The preimage of the hyperplane at infinity is a P^(n-2)-bundle over the locus
(G1..Gn)!=0 plus the fibres over common zeros. The ramification equation is
linear in the fibre coordinates with coefficients W(g1,g_i), not all zero by
independence. So both horizontal parts are irreducible and reduced, they
differ, and two components in total exclude every fibre. K_Z=-nH+(d-2)F is
adjunction for bidegree (1,d). Independent derivation: R.F.H^(n-2)=1 and
R.H^(n-1)=2d-2, the degree of the discriminant (computed for d=2..5), give
R=H+(d-2)F. The determinant is d-2, hence d=3, n<=3, and n=3 by Theorem 1.
The known map has n=d=3 with independent coefficients -2T^2, -2, T, T^3, so
the statement allows it. For n=3 a plane of P^3 corresponds to a binary cubic
form and the tangent lines in it to the multiple roots of that form, so there
is at most one; chi is 1 exactly for a double root that is not triple (R2).

## D. Wording and novelty

- Overclaims: R1, R6, R7, R8. Sections 4 and 5 stay within the proofs after
  R1; "Picard rank above two" in section 5 is an unproved remark. The title
  is broader than the theorems, which exclude one mechanism (optional).
- `PLAN.md` was changed by another worker during this review; its new
  sentence "in any dimension this class forces mu=3, n=3" needs R1 as well.
- Theorem AS is correctly described after R7. B13: the source record states
  the theorem for an actual affine line, so Abhyankar-Moh is needed to
  straighten the fibre, as the packet says. The fibre over a Wronskian zero
  is a closed curve isomorphic to the affine line on which F is injective.
  "Theorem 1 does not need B13" is accurate.
- Novelty: `rg` over `docs/restriction-library.md`, the live graph and the
  graph at `c63b7036` finds no row on field generators or on fibres mapped to
  lines and no statement of Theorem 1; the idea-reservoir query has no
  relevant match. The root identity is (C3)-(C4) of Theorem C. New as
  recorded statements are the completed picture and Theorem 1; the class it
  excludes was already empty by B13 (R8). The node cited in section 6 exists.

## Unnecessary dependencies and a stronger statement

- The determinant argument of Proposition 2 also applies for n=2 and leaves
  only d=3, so step (e) is needed for d=3 only.
- For n=3 the planes with chi=1 form one orbit of PGL_2 (T -> T+s sends e
  to e+3sc). Hence a Keller map of C^3 with an independent linear generator
  and mu>=2 is the known map up to an affine automorphism of the target and a
  polynomial automorphism of the source. Not checked by a second person.

## Limits

Not re-read at primary sources: Zariski's main theorem, purity of the
complement of an affine open set, the divisor class sequence, Abhyankar-Moh
and Gwozdziewicz. Theorems C and AS entered only through the identities
recomputed here. All rings are commutative (no left/right question).
Conventions checked: W(f,g)=fg'-f'g, homogenization to the common degree d,
orientation of J. Boundary cases checked: d=2 (N=2) and d=1.
