# Independent audit: torsion/40 nonordinary-member adapter

Date: 2026-09-21.  Scratch proof audit; no repository or Git state changed.

## Frozen inputs

Candidate:
`/home/ert/proj/jc2/research/unblock-round-20260920/torsion/40-nonordinary-member-adapter.md`

Candidate SHA-256:
`b7dd263e1843343a8ea900d6d487c9e6bdc79881a800aa14c8583316d14046e4`.
Research HEAD at review: `92a5a4d7f16a79f5d4b4382dce155a0fb4c65458`.

Directional interface C/122 has SHA-256
`ba1eedfdf366e9955625a3eee71b089608460f6fb077687e0f32b04c1e881528`;
its independent C/123 review has SHA-256
`3eaf42c4038bf71df9661e0b1a9cf1bf5e99ae4c54f8efca2dc063aa9a619345`.
The universal affine-incidence source/review C/124--125 have SHA-256
`766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9` and
`2156ddbf99e70623a49dff7e118dab9e93c69fd8eedd6e2db3348dfd9b07d1b0`.

## Verdict

**VERDICT: PASS, at the exact fixed-degree affine-profile scope below.**
The count `N(h)`, its delta-budget comparison with a generic member, and the
application of the directional C/122 line lemma are sound. The cited
one-variable Bertini argument does prove generic squarefreeness of the
derivative pencil. The parenthetical “common multiple root” explanation is
only incomplete: a single bad linear combination can have a moving repeated
root, although two independent members sharing the same root would indeed
force a common root of the pencil generators. The rational critical-value
argument gives an elementary alternative.

This PASS is not a promotion of a universal group theorem. It is conditional
on the explicit fixed-leading affine closure, exact-profile, projective
direction, and corrected fibre-surjectivity interfaces recorded below.

## REVIEWED SCOPE / FIRST BAD BRIDGE

I audited the exact `N(h)` count, generic-member/off-`Sigma` transfer, C/122
resultant coordinates and no-whole-line condition, and the universal
irreducible-resultant `H_1` and fibre-surjection inputs. I did not audit a
particular nonordinary producer, nonprimitive infinity levels, a universal
`pi_1` certificate, or a Keller-source conclusion.

**FIRST BAD BRIDGE: none in this scoped statement.** The only textual
clarification is that the optional direct sentence in torsion/40 §2 is not a
complete proof by itself; the immediately cited Bertini-for-a-basepoint-free
pencil argument is valid in characteristic zero.

## 1. Directional pencil and the count

For `g=gcd(p',q')`, put `f=p'/g` and `h=q'/g`. These are coprime. Since
`s>r`, `q'/p'` is nonconstant. The pencil `beta*f-alpha*h` is base-point
free on `P^1` after the usual degree homogenization, and Bertini on the
one-dimensional smooth source says that a generic member has a reduced
zero divisor. Equivalently, away from poles a repeated root of
`f-lambda*h` is a critical point of the nonconstant rational function
`f/h`; there are only finitely many critical values. Degree cancellation and
the pole parameter are also finite exceptions. Thus the generic member is
squarefree of degree `s-1-deg(g)`.

For a coprime polynomial parametrization the image is reduced and
birational. An affine singular parameter `tau` has branch multiplicity
`a_tau=1+ord_tau gcd(p',q')`. Nodes, tacnodes and ordinary triple points
with several smooth branches have no singular parameters and contribute one
singular image point. Outside finitely many directions—joins of singular
points, tangents through singular points, bitangents, flexes, and the finite
pencil exceptions—the singular fibres are one per singular image point and
one per simple smooth tangency. Therefore

    N(h) = #Sing(h) + (s-1) - sum_tau(a_tau-1).

The finite bitangent/flex assertion can be justified for nonordinary curves
by the C/123 field calculation: with
`lambda=q'/p'`, `eta=q-lambda*p`, and
`K=C(lambda,eta) subset C(xi)`, the separable derivation gives
`d eta/d lambda=-p`; hence `p,q in K`, and birationality gives
`K=C(xi)`. The dual parametrization is therefore birational, so its
self-intersections and ramification/flex exceptions are finite.

## 2. Generic member and `Sigma`

The comparison `N(h)=N(h_gen)` is valid when `Lambda` is understood as the
full affine closure of fixed-degree incidence conditions: nonzero leading
coefficients are fixed, `gcd(r,s)=1`, the one-place infinity type is fixed,
and the prescribed branch equations/ratios are fixed. Exact analytic types
are open nonvanishing conditions in this closure. The selected member,
assumed to have exactly those prescribed types and otherwise ordinary nodes,
supplies a nonempty open exact-profile locus.

At infinity, with `u=1/xi`,

    X=p/q=u^(s-r)*unit,    Z=1/q=u^s*unit,

and `gcd(s-r,s)=1`; hence the infinity delta is fixed and the affine delta
budget is `(r-1)(s-1)/2`. The prescribed branch deltas are fixed, so all
remaining delta is a fixed number of ordinary nodes. A generic member has
the same prescribed branch multiplicities and only nodes away from a proper
closed degeneration locus. Choose one direction good simultaneously for the
selected member and a generic member. The formula then gives the same `N`.

For the reduced universal bifurcation equation `delta(x,u')`, the selected
member has `N` distinct bifurcation values. Hence its specialization has
nonzero leading coefficient and nonzero `u'`-discriminant, so the parameter
is outside the actual C/122 exceptional set `S` (not merely a semantic
“fewer than `N`” set). This is exactly the input needed for the C/122 marked
fundamental-group isomorphism.

If `Lambda` is read as an arbitrary affine-linear family not encoding the
prescribed branch equations and open exact profile, the generic-member
sentence is not automatic. That broader reading is not covered by this
PASS. Likewise, an exact-gcd/open cell is not the full simply connected
affine closure used here.

## 3. C/122 coordinates and interface conditions

Directions are projective. The required condition is
`[alpha:beta] != [0:1]`, equivalently `alpha != 0`; the notation
`(alpha,beta)!=(0,1)` is correct only when directions have already been
projectivized. With `lambda=beta/alpha`, use base coordinate
`u'=beta*u-alpha*v` and fibre coordinate `l=u/alpha`. The resultant

    Res_x(q_x(x)-lambda*p_x(x)-u', p_x(x)-alpha*l)

is monic of exact degree `s` in `l` after a fixed nonzero rescaling. This
uses fixed nonzero degree-`r` and degree-`s` leading coefficients. Coprime
degrees give birationality, so a good directional line is not wholly in the
reduced bifurcation support. C/122 then applies to the reduced discriminant
and gives the marked isomorphism
`pi_1(A^2 minus h) ~= pi_1(Y)`.

Target translations and shears are not needed for this resultant calculation
itself. If a consumer identifies the family with the canonical C/124 affine
model, it must state that the relevant translation directions and
`q -> q+mu*p` shears are included, or explicitly transport to the isomorphic
transformed affine family. These are interface conditions, not extra claims
of this adapter.

## 4. Universal `H_1` and fibre surjection

For the full affine `Lambda`, the root-incidence source is irreducible and
the monicity of `p_x(xi)-u` makes its map to the image finite. Thus the
resultant support `D` is a closed irreducible hypersurface; taking reduced
support, the standard meridian calculation gives

    H_1((Lambda x C^2) minus D; Z) = Z.

The fibre-surjection sentence must be read as the corrected C/124--125
base-line/vertical-meridian lemma, not as the withdrawn blanket assertion
for arbitrary non-birational physical members. Over the reduced
discriminant complement the fibre is `C` minus `s` points. Each discriminant
component has a nonempty connected vertical divisor because the polynomial
is monic, and a generic vertical meridian projects once to the base
meridian. Since `Lambda x C_(u')` is simply connected, restoring those
vertical divisors makes every base lift a fibre word, so the fibre group
surjects onto the universal complement group. This is valid for the full
affine closure; simple connectedness alone is not the proof.

No step here upgrades `H_1=Z` to `pi_1=Z`. The universal group theorem and
any Hattori/line-arrangement certificate remain separate inputs.

## Conditional suffix and nonclaims

Under the stated fixed-degree affine-profile hypotheses, torsion/40 transfers
the selected nonordinary member off the C/122 exceptional set and identifies
its marked complement group with the corresponding universal group. The
universal `H_1=Z` and fibre-surjection inputs hold for the full affine
incidence space under C/124--125.

This does not cover nonprimitive infinity levels, exact-gcd opens,
non-birational members, arbitrary nonlinear moving strata, or any Keller or
unrestricted-JC conclusion. The parenthetical nonprimitive paragraph needs
its own fixed-level affine analysis and is not included in this PASS.

## Reopening condition

If the consumer drops fixed leading coefficients, the affine-closure/open-
profile hypothesis, the projective `alpha != 0` condition, or the corrected
reduced-support fibre lemma, reopen the adapter at that narrower scope.
