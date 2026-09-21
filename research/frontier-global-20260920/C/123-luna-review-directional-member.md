# Independent audit: directional ordinary-member repair

## Freeze and scope

Reviewed `/tmp/codex-directional-member-repair.md`, SHA256
`e527f1a0f382c4b8e76c952c7e7becc57140945930964a18e95e582b34b23f1c`.
The earlier failure context was `/tmp/luna-review-cusp-member-adapter.md`,
SHA256 `6a9306787918fd5cb1bfb6c84bbab8559933df137723c40738a1d5d92ae17d9d`.
Scope here is only the repaired directional adapter and its ordinary,
coprime member identification.  The universal affine-space group
`pi_1(Y)=Z` is an external conditional input, as requested; no universal
group computation is promoted.

## Verdict

**PASS (scoped; two source-text clarifications should be retained).**  The
repair removes the old projective-direction error and supplies the missing
degree, no-escape, whole-line, and ordinary-profile hypotheses.  I found no
unsupported load-bearing bridge after reading the line lemma as the standard
relative van Kampen argument described in the packet.  The two compressed
sentences identified below are wording/proof-display repairs, not additional
mathematical hypotheses.

## 1. Directional coordinates and monicity

The condition `alpha != 0` is the correct projective condition: it excludes
exactly the vertical direction `[0:1]`, where finite intersections have
degree `r` rather than `s`.  With `lambda=beta/alpha`,

    t = v - lambda*u,       l = u/alpha

is an invertible affine coordinate system.  A fibre `t=constant` pulls back
to

    q_0(x) - lambda*p_0(x) = t,       l = p_0(x)/alpha.

Because `s>r` and the leading coefficient of `q_0` is fixed nonzero, the
first polynomial has exact degree `s`, for every parameter value.  Therefore

    Res_x(q_0-lambda*p_0-t, p_0-alpha*l)

has exact degree `s` in `l`, with leading coefficient a fixed nonzero
constant (the relevant powers of `alpha` and the leading coefficients).
After rescaling it is monic.  This is the actual affine quotient by the
chosen translation direction, not an illicit reuse of the old `r`-sheet
vertical presentation.

The fixed nonzero leading constants in `w,a,b` are harmless: independent
target scalings normalize them to the monic convention used by the external
incidence-space theorem, while preserving the common derivative factor and
the complement.  Target translations are already included as affine
parameters.

For coprime `r,s`, every parametrized member is birational.  Indeed, the
degree of `C(x)/C(p_0,q_0)` divides both `[C(x):C(p_0)]=r` and
`[C(x):C(q_0)]=s`; hence it is one.  Thus the generic resultant is the
reduced equation of the actual image, and passing to reduced discriminant
support does not change its generic `l`-degree `s`.

## 2. Directional line lemma

The line lemma has the needed hypotheses.  For each fixed parameter `z`, the
map is a birational polynomial curve, the projection
`q_0-lambda*p_0` is nonconstant of degree `s`, and its singular points and
finite critical values are finite.  Outside those finitely many values, a
fibre line has `s` distinct affine intersection points.  Consequently no
whole `t`-line is contained in the reduced discriminant support.

Let `delta(z,t)` be that reduced support, `N` its generic `t`-degree, and
`S` the zero set of its leading coefficient times `disc_t(delta)`.  A
vertical factor would be a whole `t`-line and is excluded.  Reducedness in
characteristic zero gives a nonzero generic `t`-discriminant.  Hence, for
`z` outside `S`, there are exactly `N` distinct punctures in the `t`-line.

One wording correction is needed in §1: `U -> Z` is not a locally trivial
bundle over points of `S`.  The bundle is

    U^o = U intersect ((Z minus S) x A_t) -> Z minus S.

The subsequent argument is the right repair.  Over this open base the fibre
is an `N`-punctured affine line.  The base complement is normally generated
by meridians of the components of `S`; because
`(S_j x A_t) intersect U` is a nonempty principal open in an irreducible
variety, a generic vertical meridian exists and projects once to the base
meridian.  Restoring these vertical divisors turns every base lift into a
word in the fibre subgroup.  Thus

    pi_1(A_t minus V(delta(z,t))) ->> pi_1(U).

This is the exact no-whole-line/base-meridian argument needed here; it does
not assert that an arbitrary lift is itself trivial.

Over `U`, the `l`-complement is a bundle with fibre the complement of `d`
points.  Monicity supplies a global outside-root section, so relative van
Kampen after filling the base discriminant gives the coinvariant presentation

    pi_1(Y) = F_d / << g^(-1) beta(g) : beta in image pi_1(U) >>.

The same presentation holds for a fixed `z` using the `t`-line subgroup.
The displayed surjection makes the two braid-action images equal, and the
outer section identifies the free generators.  Therefore the slice inclusion
is an isomorphism on pi_1, with the expected meridian marking.  This is the
correct replacement for the old “apply Lemma L verbatim” claim.

## 3. Ordinary-profile openness and infinity

For the selected member, exactly `c` ordinary cusps imply that the common
derivative factor `w` has `c` distinct simple roots, `gcd(a,b)=1`, and the
ordinary cusp Wronskian is nonzero.  Transverse node equations in the two
normalization parameters persist by the implicit-function theorem.  Simple
cusps persist in the incidence cell as well.

The no-new-singularity budget at infinity is valid and should be written in
the explicit form supplied with the repair.  In the projective normalization,
with `u=1/x` near the unique point at infinity,

    X = p/q = u^(s-r) * unit,       Z = 1/q = u^s * unit.

Since `gcd(s-r,s)=gcd(r,s)=1`, this is one fixed Puiseux pair and

    delta_infinity = (s-r-1)(s-1)/2.

The projective image has degree `s`, so its arithmetic genus minus this fixed
infinity delta gives the fixed affine budget

    delta_aff = (r-1)(s-1)/2.

The already-persistent `c` cusps and `delta_aff-c` transverse nodes exhaust
that budget.  Thus, after shrinking the coefficient neighborhood, no extra
finite singularity can appear and none can escape to infinity.  This proves
actual ordinary-profile openness from the existing member, rather than from
a witness grid.  Fixed nonzero leading coefficients also keep the derivative
degree fixed, so smooth projection critical points cannot escape to infinity.

## 4. Finitely many good directions and the bifurcation degree

For a fixed ordinary member, `b-lambda*a` has exact degree
`s-1-c`; outside its finite discriminant/root exceptions its roots are simple
and avoid the cusp roots.  The remaining bad directions are finite:

- tangent lines through one of the finitely many singular points;
- lines through two singular points;
- bitangent directions;
- the single forbidden projective direction `[0:1]`.

The bitangent finiteness is correct, but one sentence should be sharpened:
the derivative identity `d eta/d lambda = -p` alone does not imply that two
equal dual points have equal `(p,q)`.  Use the standard characteristic-zero
fact that the Gauss/dual map of a nonline irreducible plane curve is
generically birational (equivalently, a generic tangent line has one contact
point).  Its self-intersections and singularities are therefore finite; the
remaining listed exceptional sets are plainly finite.  This is a standard
one-line replacement, not a new hypothesis.

For a good finite `lambda`, the distinct finite bifurcation values are:

    (delta_aff-c) nodes + c cusps + (s-1-c) smooth tangencies.

No event is at infinity for this direction: the fibre line has direction
`[1:lambda:0]`, whereas the curve's unique point at infinity is `[0:1:0]`.
The local node, cusp, and simple-tangency charts give distinct analytic
graphs `t=t_j(z)`.  The infinity budget and fixed derivative degree exclude
any additional graph entering from infinity.  Hence the reduced universal
discriminant has generic `t`-degree

    N_0 = (delta_aff-c) + c + (s-1-c),

and at the chosen member it has `N_0` distinct simple roots.  The member
parameter therefore lies outside the explicitly defined `S`.

Applying the line lemma identifies the actual marked complement group with
the universal affine cusp-incidence complement group.  The argument works
for every ordinary member in the stated coprime scope; it does not infer
genericity from finite computations.

## Conditional consequence and nonclaims

Once the universal affine incidence theorem `pi_1(Y)=Z` away from the
maximal graph-dual cell is supplied independently, the repaired adapter
transfers that group to every ordinary coprime non-graph-dual member.  The
graph-dual case remains the separately handled `B_(r+1)` case.  No claim is
made here for noncoprime/nonbirational types, nonordinary profiles, special
infinity, whole-line bad loci, fixed-`p` universal groups, or the universal
`pi_1(Y)` computation itself.

## Scratch clarification

The source-only v2 applies the two requested textual repairs: its bundle is
explicitly `U^o -> Z minus S`, and its finite-bitangent argument uses the
field calculation with `K=C(lambda,eta)` and the extended `d/dlambda`
derivation.  Exact v2 SHA256:

`ba1eedfdf366e9955625a3eee71b089608460f6fb077687e0f32b04c1e881528`
