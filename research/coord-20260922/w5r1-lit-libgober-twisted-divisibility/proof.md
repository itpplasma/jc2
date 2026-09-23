# Libgober/Cogolludo-Florens divisibility: literature card for the covering route

## Card (15 lines)
- Claim: supply the algebraic-only restriction (holds for algebraic plane curves,
  can fail for topological/Vitushkin-type surfaces) that the covering route lacks:
  Libgober's classical divisibility (1982) and its twisted form (Cogolludo-
  Agustin/Florens 2007), plus a surjectivity fact for links at infinity (item 3).
- Status: (1) Libgober 1982 Duke — reached only via SECONDARY sources
  (Awada-Golla arXiv:2412.15792, read pp.1-3; Cogolludo-Florens preprint, read
  pp.1-2); primary Duke text NOT accessed (Project Euclid paywalled). Marked
  QUOTED-CHECKED-SECONDARY, not primary. (2) Cogolludo-Florens 2007 — QUOTED-
  CHECKED, read arXiv v2 math/0504356 directly, pp.1-2, Theorem 1.1/Cor.1.2.
  (3) Neumann-style surjectivity — NOT FOUND within budget.
- Base commit: 9ff330f921005ca7edfd8f2efe895afe5091c3f1.
- Depends-on: none upstream; is a new input for the covering route (not yet
  used per task statement).
- Controls: fold-cusp W=(z^3+wz,w) — divisibility HOLDS (item 2's general form
  needs no line genericity), so this alone cannot exclude W; see sec.4. C3
  control (docs/control-normalization.md) — not a plane curve in C^2/CP^2, the
  divisibility theorems as stated do not apply to it (fails on object type, not
  on a computed step). RK factory S_G (research/coord-20260922/unconventional/
  ideas.md sec.3) — algebraic by construction, same non-exclusion as W.
- First gap: neither form of divisibility alone constrains b_1(U~); the general
  form's RHS carries an uncontrolled Blanchfield-determinant factor det phi_t(C),
  and item (3) (needed to promote a local infinity statement to full-group
  information) was not located. No exclusion is claimed.

## 1. Libgober 1982, Duke Math. J. 49, 833-851 (secondary-sourced only)

Primary text not read (Project Euclid `10.1215/S0012-7094-82-04933-6` gated,
no free copy found in the time budget; not in `~/Zotero` or repo `literature/`).
Quoted via Awada-Golla, "Oka and Alexander polynomials of symplectic curves and
divisibility relations" (arXiv:2412.15792v2, read locally, pp.1-3):

- Abstract, p.1: "we give new proofs of the divisibility relations for the
  Alexander polynomials of complex algebraic curves with respect to a **generic
  line at infinity**." (emphasis theirs via context)
- p.1, Introduction: "In the context of complex curves in CP2 ... the Alexander
  polynomial was introduced and studied by Libgober in [Lib82]. To define it,
  one needs to choose an **auxiliary line L**." Their own Theorem 1.1 (p.2)
  "recovers Libgober's result for complex curves," stated as:
  `(i) Delta_{C,L} | Delta_{K_inf}`; `(ii) Delta_{C,L} | hat-Delta_{K1}...hat-Delta_{Kv}.(1-t)^{b1(C u L)}`
  (irreducible C: the `(1-t)` factors drop).
- p.2: their own reproof for complex curves is stated "at least under the
  assumption that L is generic" — i.e. even the modernized argument keeps the
  genericity hypothesis on L for the classical (untwisted) case.
- p.3, Zariski-sextic example, quoting Libgober directly: "with respect to a
  generic complex line L, Delta_{C1,L}(t) = t^{-1} - 1 + t."

**Does this cover an affine curve with ONE place at infinity and a
NON-transverse line at infinity** (every polynomial curve (p(t),q(t)))? Per
these secondary quotes: NO as literally stated — both Libgober's original
formulation and Awada-Golla's reproof fix L to be a *generic* (hence transverse)
line, chosen as an auxiliary object, not the curve's own (possibly tangent)
line at infinity. A one-place-at-infinity affine curve, closed up in CP^2, meets
the line at infinity at a single point with intersection multiplicity = deg C
(maximally non-transverse), which is exactly the excluded case for this
formulation. This is the gap the task asked to surface; I cannot certify from
secondary sources alone whether Libgober's paper itself also treats the
non-generic-L case (Section 7 example only illustrates the generic case).

## 2. Cogolludo-Agustin & Florens 2007, JLMS 76, 105-121 (read directly)

Read from `literature/cogolludo-florens-2005.pdf` (arXiv v2 preprint of the
published paper; page numbers below are the arXiv PDF's, not the journal's),
pp.1-2, quoted verbatim (their Theorem 1.1):

> "Let C = C1 u ... u Cr be an affine algebraic curve with r irreducible
> components. Consider an epimorphism eps: pi_1(X) -> Z and a unitary
> representation rho: pi_1(X) -> GL(V), such that F is a subfield of C, closed
> by conjugation. Let s = #Sing(C) and consider (S_k^3, L_k) the local spheres
> and link singularities, k=1,...,s plus the **link at infinity (S_inf^3,
> L_inf)**, where S_inf^3 = boundary(B^4). ... If the Alexander modules of L_k
> are torsion for any k, then
>   alpha . prod_{k=1..s,inf} Delta_{eps_k,rho_k}(L_k)
>     = Delta_{eps,rho}(C) . Delta_{eps,rho}(C) . det phi_{eps,rho}(C),
> where alpha = prod_l det(Id - rho(nu_l) t^{eps(nu_l)})^{s_l - chi(C_l)}."

Crucially, X here is "the exterior [of C] in a **sufficiently large ball B^4**"
(p.2), and L_inf is literally the curve's own link at infinity — no auxiliary
generic line is chosen. This IS the ONE-place-at-infinity, non-transverse case:
it is covered, with the infinity factor entering as `Delta_{eps_inf,rho_inf}(L_inf)`,
the (twisted) Alexander polynomial of the actual link at infinity, subject only
to that link's Alexander module being torsion.

Specializing rho trivial, eps sending every meridian to 1 gives Corollary 1.2
(p.2, quoted): "Let Delta_C be the classical Alexander polynomial of X, and
Delta_{Lk} the local Alexander polynomials. If phi_t(C) is the intersection
form with twisted coefficients in Q[t^{+-1}], then
  (t-1)^{1-chi(C)} . prod_{k=1..s,inf} Delta_{Lk} = Delta_C^2 . det phi_t(C)."

This is the geometric form of Libgober's divisibility that does NOT require an
auxiliary generic line (per their own remark, p.2: "Corollary 1.2 provides ...
a geometrical interpretation of Libgober's Divisibility Theorem [21]" — the
genericity hypothesis is absorbed/removed by using the actual large-ball
exterior). The needed transitive-permutation-representation case (rho: pi_1 ->
S_mu transitive) is stated as the general form of Theorem 1.1 above with V a
permutation representation; I did not read the later section (Thm 5.6, the
full proof) confirming the S_mu specialization explicitly — the intro's
Theorem 1.1 is already the general statement, but I have not independently
checked the S_mu case is literally an instance without further hypotheses.

## 3. Surjectivity of link-at-infinity pi_1 -> pi_1(C^2\C): NOT FOUND

Searched: (a) Neumann's own preprints page (math.columbia.edu/~neumann/preprints/)
— does not list "Complex algebraic plane curves via their links at infinity"
(1989); only later related papers. (b) Web search for the 1989 Invent. Math.
paper text — Springer-paywalled, no free copy found. (c) Web search for the
surjectivity statement directly — returned Rudolph's survey "Knot theory of
complex plane curves" (arXiv:math/0411115), read pp.1-3: no surjectivity
statement in the pages read (only front matter/abstract/foreword). Status:
OPEN / NOT FOUND within the 25-minute budget. Not invented, not claimed.

## 4. One consequence for the Keller setting (roots at t=1 / b1(U~))

From Corollary 1.2: `(t-1)^{1-chi(C)} . prod Delta_{Lk} = Delta_C^2 . det phi_t(C)`.
The `(t-1)` power on the LHS is an explicit, computable exponent (`1-chi(C)`);
any additional vanishing of `Delta_C` at t=1 must be matched on the RHS by
`det phi_t(C)`, whose value the divisibility relation itself does not fix.
So divisibility **permits** essentially any order of vanishing of `Delta_C` at
t=1 that is compatible with SOME value of `det phi_t(C)` — it is not, by
itself, a clean numerical cap. Consequently it does **not** directly constrain
`b_1(U~)` in the Alexander-duality identity `H_1(A^2\D) = Z^{c(D)}` without an
independent bound on `det phi_t(C)` (the Blanchfield determinant), which this
session did not obtain.

**Does divisibility need algebraicity?** Yes, on the evidence read. Item (1)'s
classical form needs a chosen line to be an algebraic hyperplane made generic
against C — no such auxiliary line construction exists for a merely smooth or
topologically-knotted surface. Item (2)'s general form is proved (per
Cogolludo-Florens p.3, quoting Libgober) using that "the complement of the
(affine) curve has the homotopy type of the 2-dimensional complex corresponding
to [the Zariski-van Kampen/braid-monodromy] presentation of the group" — a
fact specific to algebraic (or at least holomorphic, braid-monodromy-bearing)
curves. A topologically knotted complex surface without such a presentation is
not covered by the proof as summarized, and the theorem is not claimed to hold
for it; I found no counterexample computation, only the structural dependence
on the algebraic presentation.

## Controls (where each fails to exclude)

- **Fold-cusp W=(z^3+wz,w)**: algebraic, one place at infinity. Item (2)'s
  general form applies directly (no genericity needed) and divisibility HOLDS
  for W's curve — matching the task's framing exactly: this literature input
  alone cannot exclude W; any exclusion must come from elsewhere (Alexander
  duality in the source, or a computed bound on det phi_t for W specifically,
  neither attempted here).
- **C3 control** (`docs/control-normalization.md`): both divisibility theorems
  are stated for a plane curve C subset of C^2 or CP^2; the control is not of
  this form, so the theorems are vacuous/inapplicable to it, not merely
  non-exclusionary — this is a difference in object type, not a computed step.
- **RK factory S_G** (`research/coord-20260922/unconventional/ideas.md` sec.3):
  algebraic by construction, so as with W, item (2) applies and divisibility
  HOLDS; no exclusion from this input.

## First gap / next step

This round only supplies raw algebraic-only material; no exclusion is claimed.
The concrete next steps: (a) obtain Libgober 1982's primary text (or a fuller
secondary account) to check whether it independently treats a non-generic /
tangent line at infinity, since Cogolludo-Florens' general form suggests the
genericity restriction is removable; (b) locate item (3)'s surjectivity fact
(Neumann 1989 or an equivalent handle-index argument) to convert the local
infinity Alexander-polynomial data into a statement about all of
`pi_1(C^2\D)`, not just the infinity link; (c) failing (b), attempt an
independent bound on `det phi_t(C)` for the Keller family directly.
