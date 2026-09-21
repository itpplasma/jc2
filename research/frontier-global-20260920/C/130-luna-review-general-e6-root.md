# Independent topology review: general E6 root packet

## Freeze and scope

Reviewed `/tmp/astra-general-first-e6-geometry.md`, SHA256
`382294a17197a323dfdba5e3a1f18bb600e55681f8234165eb4ded4ae407b2c6`, in its
entire 376-line form.  This review covers §§1--4 only: the nonempty connected
E6 stratum, the finite and infinity charts, local specialization, and the
degree-raising transport.  The §5 peripheral assertion and the degree-five
root-isomorphism seed are treated as explicit external inputs, not reviewed
or discharged.  The supplied checker was independently replayed (exit 0,
checker SHA `eb13e75464d063159fbafaae5ef1f4e7b3b17d28dea40b091195557e213b474b`).

## Verdict

**REPAIR (conditional, with an exact local-topology repair).**  Sections 1,
2, and the compact/far-root part of §4 are mathematically coherent.  The
first under-justified bridge is in §3: the scaled quartic limit and the
three-singularity ledger do not, by themselves, identify the *chosen local
bidisc complement together with its boundary/root-map data* with (B_4).
The packet gives most of the intended argument (Rouché and a compact core),
but this boundary-relative isotopy must be stated and proved before the
van Kampen pushout and the induction are unconditional.

## §§1--2: checks that pass

1. In §1, the polynomial (F) in the multiplicity-stratum argument is the
fiber polynomial (F(z)=f(z)+az+b).  Thus the codimension calculation is
actually about the discriminant of the target family, not an unrelated
coefficient slice.  The (F_2=F_3=0) cases, including the (F(0)=0) and
(F'(0)\ne0) subcase, give the stated independent tangent vectors.  The
reciprocal-Newton argument excludes the one/two-distinct-root exceptions,
and the (k\ge3) strata have image dimension at most (n-4).  Taking the
closure of those finitely many proper images gives a genuine proper bad
set, so a nonempty generic E6 fiber exists.

2. The assertions that (J(0)\ne0) and δisc\(_tJ\ne0) describe the open
stratum are consistent with the order-four cancellation at (t=0), the
two small roots of (q_f), and the nonzero leading coefficient.  The
ordinary cusp/node cases are separated by distinct roots and distinct
tangent directions.  The resulting Zariski-open subset of the irreducible
centered coefficient space is path connected over \(\mathbb C\).

3. The finite E6 chart in §2 is exact, not merely a jet calculation.  The
shear coefficient (3\alpha/4), the reparametrization
(v=u+\alpha u^2/4+O(u^3)), the mod-3 division, and the final inverse
(h\mapsto h+B_1h^2) do give ((v^3,v^4)) uniformly in parameters.  The
division by (X_1) is legitimate because (D(0)=0).

4. The infinity computation has a nonzero unit at (u=0) when (c_n\ne0),
so no hidden infinity branch is introduced in this scope.  The horizontal
field/relative-pair propagation invoked from C/79 is the needed external
input for moving through the connected generic stratum; it is not silently
being replaced by a statement about abstract singularity types.

## First gap: local specialization in §3

The epi from the E6 local group to the nearby group is standard once the
collar is fixed.  The problematic sentence is the assertion that the nearby
local complement has “actual four-root group (B_4)” because, after
(z=\sqrt\eta,w), the family tends on compact sets to

\[
  w^4+w^2+Aw+B,
\]

and the two cusps and one node give the same relations as the ordinary
quartic.  A scaling limit and a count of singular points do not alone
control the complement of the original bidisc: the parameter boundary, the
root-disc boundary, and any projection critical values between the compact
core and that boundary must remain disjoint from the discriminant.  Also,
C/79's global ordinary-quartic root isomorphism can be used only after the
local core has been identified with the corresponding quartic pair, including
the boundary map to the root configuration space.

This is a precision gap, not evidence of a false claim.  The packet's
Rouché discussion is the right mechanism but currently compresses the
relative-isotopy conclusion into “ordinary relative charts transport this
core and its relations.”

## Exact repair

Add the following finite-core lemma before invoking the local (B_4) claim.

* Normalize the quartic coefficient and write the rescaled family
  (P_\eta(w;A,B)=\eta^{-2}(f(\sqrt\eta w)+\eta^{3/2}Aw+\eta^2B)).
  Choose a compact projection core (K_0) for (P_0=w^4+w^2+Aw+B), with a
  collar whose parameter boundary misses the quartic discriminant and whose
  fixed root/projection circle misses all critical values.  Enlarge it only
  enough to contain the two cusp events, the node event, and the three
  generic-fiber punctures.
* On the collar and on the fixed (t)-circle, use uniform convergence and
  Rouché.  For every sufficiently small nonzero η, the four local roots stay
  in the chosen root disc, the two zeros of (f_\eta'') and the two zeros of
  δisc\(_zq_{f_\eta}\) remain the only local projection events, and no
  discriminant point crosses either parameter boundary.  This is a uniform
  statement for the whole interval (0<|\eta|\le\eta_0), not just a
  pointwise limit.
* Integrate a parameter-dependent horizontal vector field on the resulting
  compact pair, fixed on the collar, to obtain an isotopy of pairs and an
  isotopy of the four-root maps.  It identifies the nearby local complement
  and its boundary inclusion with the selected quartic core.  Applying the
  ordinary-quartic root isomorphism from C/79 (or its van Kampen proof on
  this core plus the collar) now gives (L_\eta\cong B_4), with the exact
  boundary maps required for the pushout.

With this lemma, the local van Kampen diagram is valid:

\[
 \ker\bigl(\pi_1(\mathbb C^2-D_f)\to
   \pi_1(\mathbb C^2-D_{f_\eta})\bigr)
 =\bigl\langle\!\langle\operatorname{im}\ker(\ell)\bigr\rangle\!\rangle.
\]

The collar and the outside projective pair are then covered by the ordinary
finite/infinity charts, and the three local meridians normally generate the
finite local kernel as stated.

## §4 degree raising

Conditional on the repaired local lemma, the degree-raising argument passes.
For a compact set containing the finitely many old kernel nullhomotopies,
choose a root circle uniformly enclosing the (m) old roots.  For

\[
  g_\varepsilon=f_m+\varepsilon z^{m+1}
\]

and sufficiently small ε, Rouché gives those (m) roots plus one unique far
root (z_\infty=-1/\varepsilon+O(1)).  “Simple” must mean a uniform derivative
bound; indeed for the monic leading terms

\[
 g_\varepsilon'(z_\infty)+a
   =(-1)^m\varepsilon^{-(m-1)}(1+o(1)),
\]

uniformly for bounded (a).  Hence the far critical-value branch is outside
the compact target core (its scale is (\asymp\varepsilon^{-(m-1)})), rather
than merely being a separated root.  Choose the coefficient perturbation into
the generic (S_{m+1}) stratum only after this compact core and all collars
are fixed; take it small enough to preserve the relative pair isotopy.

The far root is a single-valued strand in a simply connected far disc, so its
configuration-space loop is nullhomotopic.  The transported old kernel
nullhomotopies therefore kill the transported local generators; the repaired
local specialization identity and the ordinary degree-((m+1)) root
isomorphism then give the new root isomorphism.  The finite compactness order
of choices is: core/nullhomotopies, root circle and collars; then ε; then
the generic coefficient perturbation.  No infinity isotopy is needed in this
step.

## Nonclaims

This review does not assess §5's full peripheral-centralizer assertion, does
not promote the degree-five source seed, and does not claim that the supplied
checker proves topology.  Once the finite-core lemma above is inserted, no
additional gap was found in §§1--4.
