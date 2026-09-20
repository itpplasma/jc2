# E compact-inertia continuation: integration and independent review contract

20 September 2026. **AUTHOR-PROOF handoff; no independent pass asserted.**
Authoring route: GPT-6 Astra Pro. This is a scoped integration proposal, not
PLAN.md, a canonical proof graph, or a claim that E/JC2 is complete.
Pre-write main: `c50fb65aefffb0982301ecd0b9fd94bd21e2f36e`.
The comparison from `cdc40d3c35e3a864c44913193abadb1851414946` adds an
unrelated degree-inequality review and dashboard changes; neither research
note or its load-bearing inputs changed.

## 1. New source-forcing content

The finite-lattice/interpolation route is not reopened unchanged. This
continuation uses the original rational total field, a rational boundary
compactification of the polynomial plane, the exact original affine unit
group, and the nowhere-zero affine Keller differential. It permits moving
punctures and a moving polar line bundle.

Under compact UNPOINTED isotriviality of the actual generic P-fibre:

- Note 01 identifies every finite rational fibre with a branch value of the
  faithful MINIMAL trivializing cover Gamma->P1. Unramified finite values
  have genus g; ramified finite values have genus zero. The central quotient
  fibre has multiplicity equal to the base inertia index, which cannot
  persist as a positive-genus component of a reduced irreducible plane fibre.
- Note 02 proves that the actual polar divisor must move nontrivially in
  Picard space and forces a NONZERO G-equivariant correspondence
  Phi_E:Jac(Gamma)->Jac(C0). Rationality simultaneously gives
  (H0(omega_C0) tensor H0(omega_Gamma))^G=0. Its nonzero differential image
  must therefore have an irreducible type sigma whose dual is absent from
  H0(omega_C0). Every dual-stable holomorphic-type support is excluded,
  including all elementary-abelian-2 splitting groups, at all degrees.
- Coupling the two notes forces g(Gamma)>=1 and at least two rational finite
  fibres. If infinity is unramified, at least three are necessary. The exact
  weighted equation is

      sum_(finite rational c)(1-1/m_c)+(1-1/m_infinity)
          =2+(2g(Gamma)-2)/|G| >= 2.

The polar correspondence is genuinely constructed from the source divisor,
not assumed. The remaining hypotheses about the compact generic curve are
NOT constructed from an arbitrary Keller pair.

## 2. Frozen files and verified writes

All paths below are relative to this directory. The create-file actions
updated remote main, preserving any concurrent parents. Each mathematical
file was fetched back at its returned commit. Its local UTF-8 Git blob hash
matches the remote blob exactly.

| file | creation commit | Git blob |
|---|---|---|
| 01-unpointed-inertia-and-rational-fibres.md | 773cd541dcb371603c5ef66a045697782a8cec88 | 2f9fa3755089a1287028dbcfc98f833893d2e6bb |
| 02-polar-correspondence-and-hodge-exclusion.md | 84d6d72206e535f9a10e616933319f2373214199 | 9c86380ce383c8116c3f635bc8618770b51cf563 |

Actual parents, read from the Git commit API, are respectively

    9c22764dfce628405f34d759c5418d6676401307
    982c322d4637e7d51cc102d544ea62e501a11075.

The historical pre-write pins in the research notes are e7d86783 and d80a74c7.
Their differences from the actual parents reflect concurrent contents-API
commits, not a branch reset or force push. Comparisons through d80a74c7 and
cdc40d3c cover the intervening files. No existing file was overwritten and
no shared dashboard was edited.

SHA-256 of the exact research files:

    3369159b8d4fea42f1ec747d891141ad453a3c2a7212e72a247a85c06b509b27  01
    49705a5c6d874a603fa130845978503a634ad67f38cfe2c63e6267019411f511  02

This integration file's own returned commit and final live head belong in
the delivery record; no self-referential future hash is guessed here.

## 3. Logical dependencies and remaining parent

UI in note 01 needs: every P-c irreducible as a polynomial (hence reduced),
the ORIGINAL rational field and rational-boundary pencil, genus >=2,
compact isotriviality, faithful minimal descent, the cyclic-quotient
resolution calculation, and the over-base surface factorization theorem.
It does not need the Keller mate or the polar line-bundle argument.

PH in note 02 needs: actual rational field, geometrically integral genus >=2
curve, compact isotriviality, O(U)^*=k^*, and dq nowhere zero on U. It uses
note 01's faithful descent construction, NOT its all-fibre genus theorem.
Only note 02 Section 7's finite-value budget adds UI's polynomial hypotheses.
This separation prevents a circular argument between the special fibres and
the nonzero correspondence.

The source unit/coframe and old balanced-divisor norm contradiction are the
reviewed core of E-GENERIC/05. Its old review does not certify the new pole
correspondence, invariant-form extension, representation exclusion, or their
application. Those are new AUTHOR-PROOF statements pending fresh review.

The present restricted source sector is excluded when the compact
isotrivial monodromy's holomorphic support is dual-stable. The universal
E source parent is NOT removed. A surviving isotrivial source must have a
positive-genus minimal cover, the full rational-fibre budget above, and an
actual polar correspondence supported on unpaired complex types. Generic
curves with nonconstant moduli are untouched. Neither rationality nor the
Keller coframe has been proved to force dual-stability or compact
isotriviality in general.

A regular unpointed horizontal lift on the complete generic curve would
supply compact isotriviality by the old compact-flow/algebraization
consumer. Affine commuting fields and finite normalization transport do not
supply that compact lift. No claim to have repaired infinity is made.

## 4. Proposed canonical records, for coordinator integration after review

Stage three claims, with their statuses kept separate from novelty:

    E_COMPACT_INERTIA_PROFILE — AUTHOR-PROOF
      Full finite-value genus/multiplicity profile under unpointed
      isotriviality of an all-irreducible polynomial pencil.

    E_POLAR_HODGE_SOURCE_CONSTRAINT — AUTHOR-PROOF
      Actual nonzero polar correspondence, no invariant product two-form,
      and exclusion of dual-stable holomorphic-type support.

    E_COMPACT_RATIONAL_FIBRE_BUDGET — AUTHOR-PROOF
      Depends on both preceding claims: positive-genus minimal splitting
      curve and weighted finite-rational-fibre/infinity equation.

These would narrow the compact-isotrivial part of E, not turn the generic
producer green. Keep the old weighted-moment route parked absent a NEW
whole-plane identity. The source features used here satisfy that reopening
condition, but do not grant permission to rerun its unchanged interpolation
or raw-stability arguments.

All novelty labels remain NOVELTY-UNRESOLVED. Quotient surfaces, Jacobian
correspondences, Hodge representations and Riemann--Hurwitz are classical.
No historical priority or publication-level novelty is asserted for this
combination without a separate literature comparison.

## 5. Finite independent Luna obligations

L1. Rebuild faithful minimal Galois descent. Check that a genus >=2 constant
curve has a finite constant automorphism scheme. Taking an arbitrarily
larger splitting field may introduce fake ramification and cannot be used
for UI or the rational-fibre budget.

L2. At the generic central quotient divisor distinguish base inertia,
product-to-quotient normal ramification and residue degree. The last two
are 1 and m; therefore the central fibre multiplicity is m. Reconstruct the
cyclic-quotient local charts and rational exceptional curves.

L3. Apply common point-blowup factorization OVER P1 to actual proper smooth
surfaces. Confirm persistence of every positive-genus component with its
multiplicity. On the original-plane model, exactly one finite-fibre
component is nonboundary and it has multiplicity one. Do not infer that a
rational affine fibre is A1, C*, nonsingular, or unramified for Q.

L4. Prove the balanced divisor D has infinite order using BOTH constant
units and the affine dq coframe. The positive-degree E is not torsion.
Check invariant CLASSES versus linearized line bundles and both norms.

L5. Construct the horizontal polar divisor, its finite flat family, and
its actual Picard map. Prove nonconstancy before using the Jacobian
universal property. Check that positive genus of Gamma follows also by
pulling back a nonzero invariant differential, so no genus hypothesis of
the Jacobian import is assumed circularly.

L6. Check Phi_E=sum n_j(alpha_j)_* beta_j^* and its differential trace
through every polar collision, pole multiplicity and residue extension.
Verify the G-action, including the inverse-pullback convention. These
traces are not source-field traces or normal residues.

L7. Reconstruct extension of invariant two-forms on each cyclic quotient
resolution: the character-lattice inner product with an exceptional ray
is a positive integer, so the form has nonnegative order. This is not an
unsupported projective-extension assertion. Then verify rational-surface
vanishing and the dual-support representation argument without assuming
equal dual multiplicities.

L8. Couple the two theorems to the all-value Riemann--Hurwitz equation.
Retain infinity and the faithful minimal cover. Rebuild the odd-n Kummer
control's genus, indices, complete differential bases and unpaired
characters. The localized extra-unit control and retained affine critical
points of the polynomial control must survive at exactly their stated
scope.

These are finite proof/applicability obligations, not claims a finite CAS
run could certify all the geometry. No fresh review is asserted in this
handoff.

## 6. Primary literature staging

The exact primary inputs were read in this continuation, with the printed
Milne pages also visually inspected:

- Stacks 54.17.2, tag 0C5S, common point-blowup factorization for proper
  integral regular surfaces over a Noetherian base. Applies to the two
  smooth projective surfaces birational over P1. Does not assert unchanged
  boundary graphs or extend an arbitrary form.
- Stacks 109.7, tag 0DST, automorphism schemes; combine finite type and
  characteristic-zero smoothness with H0(T_C0)=0.
- Stacks 44.6, tag 0B9R, Picard representability and proper smooth degree
  components of a complex smooth projective curve. A complex point provides
  rigidification; the relative divisor supplies the actual Picard morphism.
- J. S. Milne, Jacobian Varieties, author version 12 June 2021 of the 1986
  Arithmetic Geometry chapter: Proposition 2.2 p.6, Proposition 6.1 p.19,
  Corollary 6.3 p.20. Uses complete nonsingular curves with rational base
  points and identifies differential pullback/universal homomorphisms/
  divisorial correspondences. All these base points exist over C.
- Stacks 53.12, tag 0C1B, characteristic-zero Riemann--Hurwitz with residue
  degrees, used on the actual finite base cover and line-to-curve argument.

Primary addresses for bibliography integration:

    https://stacks.math.columbia.edu/tag/0C5S
    https://stacks.math.columbia.edu/tag/0DST
    https://stacks.math.columbia.edu/tag/0B9R
    https://www.jmilne.org/math/xnotes/JVs.pdf
    https://stacks.math.columbia.edu/tag/0C1B

## 7. Synchronization and execution record

Initial main was 4a2b9c28. Strategy changes at 1df83282 parked unchanged E
interpolation and permitted genuinely whole-plane arguments. After e7d86783,
this continuation committed note 01. At d80a74c7 the comparison included the
new C0 whole-plane submersion control: it has three reducible fibres and
nonconstant generic units, so it is not an input satisfying PH. Note 02 was
then committed. The comparison to cdc40d3c added C0 review/handoff material
and this note 02, not a changed mathematical premise. The last c50fb65a
comparison adds only an unrelated numerical-degree review and dashboards.
Concurrent files, reviews and source coordinates were not overwritten.

Actual operations: GitHub ref/file/compare reads; two successful contents-API
research commits with remote readback and parent verification; primary web
and PDF reading; local UTF-8/git-blob/SHA-256 checks. The local hashes match
the exact remote research blobs. This handoff will be verified in the same
way after its returned commit.

Not performed: a local repository checkout, mathematical CAS, full repository
gate, Lean, an independent reviewer, or background research. The attempted
local git ls-remote failed because github.com DNS resolution was unavailable;
remote writes use the authorized GitHub connector. Therefore no local git
push or gate result is claimed. Packaging hashes verify delivery bytes only,
not the mathematical theorems.
