# Independent audit of the three-polar residue adapter

22 September 2026. Fresh Astra Low review; no escalation required.

VERDICT: PASS.

REVIEWED SCOPE: Sections 2–3 of `../rational-residue-triad-max.md`:
an actual plane Keller source with geometrically rational generic
first-coordinate fibre and exactly three mate-polar ends produces the
stated polynomial unit ideal, Hamiltonian identity, and birational
generator. The coordinate obstruction applies when any of A, B, B-A
is a polynomial coordinate. Non-Gorenstein triple fibres are included.

FIRST BAD BRIDGE: none.

## Frozen inputs

Review base: `bcf9628d1b4e1b447a943d7a2cd02c7f06d7ccc3`.
Independently recomputed SHA-256 values:

```text
rational-residue-triad-max.md
d17f755d65be4d4fa225700989a7aaffc0dcd36b5dc1aeebd1177cb846ce04fc
/tmp/jc2-rational-residue-triad-max.patch
452d3afb1e9b023961526d817df8865e367c548139ea341e58e5a518f3bb6eb2
proof.md
fe535bb6f1f41070a07826738f65cda8a76a47e4cf0c508297fb73c24a30d837
review-astra/review.md
01c2c65055768bc8b3a7de6364c6a03c190f0e2e957bcd2e4eedb08315d92350
continuation-max.md
ceafae0abd0a5413649285b752207e55448639631b012919891a23fe78477717
../universal-two-map-geometry-max/01-directional-ramification-bound.md
aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac
../universal-two-map-geometry-max/review-astra/review.md
3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70
```

I read the candidate, polar-section proof and review, the relevant
continuation and its source review, the exact complete-support and
generic-integrality arguments with their existing review, the reviewed
three-polar controls, the carrier contract, and the C3 control. Unchanged
scoped dependency reviews are reused. This is not a new audit of the
literature discussion in Section 1 or a historical novelty assessment.
Only this review file was written; no authoritative state was promoted.

## Reconstruction of the source adapter

The exterior cover argument depends on complete nonproper-support
finiteness over U, not on the number two. Filling each cyclic annulus
cover gives a smooth local section and prevents collisions at special
parameters. With three generic poles, the resulting finite étale divisor
over the affine line therefore splits into three sections. The actual
finite V-chart and original open plane are unchanged.

The Section 2 source proof of the continuation likewise extends before
its final component count. A fibre component maps finitely onto the
vertical projective line, so meets infinity. It meets the original plane
because otherwise its finite part would be a vertical missing prime.
The source submersion makes its generic multiplicity one. Normal surface
local rings are Cohen–Macaulay; quotienting by U-c removes embedded points.
Flatness over the base, generic P1, and proper cohomology give connected
reduced arithmetic-genus-zero fibres. Each component carries a marked
smooth point, hence there are at most three components.

For such a curve the normalization length identity is
sum(g_i)+sum(delta_p)=r-1. Connectedness forces the incidence-graph
inequality sum(b_p-1)>=r-1, while delta_p>=b_p-1. All inequalities
are equalities. At each point the original local ring lies in the
common-residue subring of the normalization; the latter already has
colength b_p-1. Equality proves the asserted seminormal multiple-point
model, including the nonplanar triple point. No node-only or Gorenstein
assumption has slipped into this step.

To check finite flatness directly, a regular parameter sequence at a
closed point of the target surface is a system of parameters in each
finite source local ring. Cohen–Macaulayness makes it regular. The finite
pushforward is therefore maximal Cohen–Macaulay over the regular target
local ring, hence free. Localization gives local freeness everywhere.
Finite duality then identifies the relative dualizing module with
Hom(rho_*O_Z,omega_target/base); this is the finite-map dual of a smooth
relative curve. Because rho_*O_Z is locally free, this formula commutes
with U=c and supplies the fibre dualizing sheaf. It is flat over the
base even when it is not invertible on Z.

The residue exact sequence is supported at D, where the family is
smooth and omega is invertible. Twisting by this Cartier divisor causes
no problem at the other, possibly non-Gorenstein points. Fibrewise
duality gives H1(omega(D)) dual to H0(O(-D)), which is zero.
Here the canonical-module endomorphism identity Hom(omega,omega)=O
for a Cohen–Macaulay curve justifies the usual twisted duality formula
without assuming omega is a line bundle. Alternatively the explicit
normalization description of dualizing differentials gives the same
vanishing and dimension directly. Rank two and proper base change follow.

The kernel of the marked-residue map is H0(omega), of dimension zero
because the complete fibre has arithmetic genus zero. The sum of the
marked residues is zero, including at a triple point: the branch
residues there sum to zero, rather than requiring pairwise cancellation.
Both spaces have dimension two. Thus fibrewise residue isomorphisms and
Nakayama give the asserted global constant residue module.

Most importantly, the no-common-zero argument covers every retained
component. For a chosen retained point p on T, choose a mark on T and
a distinct mark anywhere. The incidence tree gives a unique path between
them. On T its differential has precisely two distinct simple poles:
either both chosen marks, or the first mark and the outgoing intersection
branch. A two-simple-pole differential on P1 has no zeros. All other
intersection branches carry zero differential as necessary. Since p is
in the smooth source fibre, it is neither an intersection nor a mark.
Its differential is a constant linear combination of the two prescribed
residue sections. They cannot both vanish at p. This also explicitly
handles each arm of the triple-fibre control.

On the smooth source, relative one-forms wedge with du unambiguously
and yield polynomials in the fixed frame dx wedge dy. Since du is
nowhere zero, the preceding argument makes their coefficients A,B a
unit ideal. On the generic P1, the three rational marked points define
a degree-one coordinate t over C(u), so C(u,t)=C(x,y). In characteristic
zero delta(t) is nonzero. The formulas

```text
A=delta(t)/t, B=delta(t)/(t-1), B-A=delta(t)/(t(t-1))
delta(B/(B-A))=(B delta(A)-A delta(B))/(B-A)^2
```

give every claimed nonvanishing, the correct quotient t, and the exact
sign in the polynomial identity. There is no scalar-frame or rational
extension gap.

## Coordinate obstruction and calibration

For source coordinates (A,s), let d=Jac(A,s) be their nonzero constant.
Replacing u by d*u expressed in these coordinates puts the equation
in the displayed standard Jacobian form and preserves critical points.
With A=x, the unit ideal gives B(0,y)=b in C*. Modulo x^2,
B=b+xH, u=c+xg(y), and the equation gives -b*g'=b^2.
Thus u_x on x=0 is -by+d0, while u_y vanishes there. The critical
point follows. No bound on the degrees or irreducible fibres is used.

Swapping A and B reverses both sides of the identity with u unchanged.
Replacing the pair by (B-A,B) reverses the unadjusted left side, so
replacing u by -u restores the equation. The unit ideal is unchanged.
These verify both additional coordinate cases.

The calibration can be verified independently without a computational
oracle. Set r=xy-1/x=B/A; then substitution gives
u0=1-r-x*r*(r-1), with x=(1-r-u0)/(r*(r-1)) and
y=(xr+1)/x^2. Hence the stated field generation holds.
The gradient is (y+2xy-3x^2y^2, x+x^2-2x^3y), which vanishes at
all three displayed points. In coordinates (x,r), Jac(x,r)=x and
u0_x at fixed r is -r(r-1). Consequently delta(r)=-x*r(r-1),
so B*delta(A)-A*delta(B)=-x^2*delta(r)=x^3*r*(r-1)
=A*B*(B-A). Also xy*A-B=1. These direct independent calculations
verify the calibration and its precise failure of submersion; no author
run is being reported as an independent run.

REPLACEMENT ARGUMENT: none required. The expanded local duality and
triple-point explanations above justify the candidate's existing steps.

CONDITIONAL SUFFIX THAT SURVIVES: A proof of the open nonsingular-triad
obstruction in Section 4 would exclude actual rational three-polar
Keller sources by this adapter. That obstruction is not established here.

UNNECESSARY DEPENDENCIES: The conic classification, canonical torsion,
global Gorensteinness, and the literature shortcuts in Section 1 are
not needed. The coordinate obstruction does not need birational field
generation or a polynomial mate.

NON-CLAIMS: No exclusion of all three-polar sources, bound k<=2,
unrestricted JC2 result, or historical priority. With more marks, a chosen
triple need not reach every retained component; the unit-ideal proof
does not generalize that way. The decisive geometry uses curve fibres
and genus-zero dualizing residues. The existing C3 control has surface
fibres and is not excluded by this argument.

REOPENING CONDITION: A changed complete-support/source dependency,
changed residue or source-frame construction, or a concrete defect in
this scoped reconstruction. The general polynomial obstruction remains
open and requires a new proof or exact counterexample of its own.
