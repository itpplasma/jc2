# Independent review: "The actual positive orbit is a compact intermediate extension"

Reviewer: fresh independent pass (Sonnet worker), 22 September 2026.
Target: `../proof.md` at its stated base `9b5eb29b...`, on top of pre-write
main `51df2393...` (matches current repo HEAD `300393d4` up to unrelated
intervening commits). No prior review of this file found in-repo.

## Verdict

**Theorem (1) (Sections 1-6): INDEPENDENT-PASS-WITH-SCOPE.**
Scope: the D-module identification `N_+ = H ∩ V = IC_D(L_V)` and the
equivalence (a)⇔(b)⇔(c) are internally valid *as literature-conditional
statements*, resting on [DS] Prop. 0.8 and Thm 0.3 (imported, not
re-proved here) and on [D] 4.2.6 (global complex semisimplicity, imported
correctly — the note is careful to use only the *global* statement, not a
false local-semisimplicity claim; see its own Control 2). Applicability to
the actual plane Keller pair (not a punctured/abstract carrier) is checked
explicitly in Section 2 (no affine critical points, n_c=1, infinity handled
via P2×A1 homogenization) and in Controls 1/3/4, which correctly separate
this source from the abstract/punctured counterexamples. I did not
independently re-derive [DS] Prop. 0.8 (its proof is stated by the authors
of [DS] itself to be left largely to the reader); this import is QUOTED,
not re-checked, and is the main unclosed dependency of (1). I found no
internal bug in Sections 3-6: the torsion-freeness of H/C (3), the
semisimple splitting transported by Riemann-Hilbert + intermediate
extension (4), and the point-supported-quotient vanishing argument for (1)
(4) are each standard D-module facts applied correctly to the stated
objects, and the note is honest that it proves NO monodromy triviality.

**Section 7's forward-looking target: FAIL (as stated — provably
unreachable, not merely open), given the near-automatic rationality of the
compactified pencil.**

## The Deligne global-invariant-cycle inconsistency

Section 7 poses the remaining goal as OPEN:

    T_c|V = identity for every finite exceptional c,

and even offers a weaker fallback: "produce a nonzero compact sublocal
system with trivial finite local monodromy" whose intermediate extension
the finite-connection consumer then excludes.

Both targets are asking for a nonzero sub-local-system L ⊆ L̄ (L̄ = compact
H¹ of the pencil, restricted to U ⊆ A¹) with **trivial local monodromy at
every finite point of A¹**. But U ⊆ A¹ means U = P¹ ∖ ({finite bad
points} ∪ {∞}), and π₁(U) is the *free* group generated exactly by loops
around those finitely many finite bad points — there is no independent
generator "at infinity" (the loop at ∞ is the inverse of the product of
the finite generators, since C ∖ {k points} ≅ P¹ ∖ {k points, ∞}
topologically). So **"T_c = I for every finite c" is not a local
condition — it forces the whole monodromy representation of π₁(U) on L
to be trivial**, i.e. L consists entirely of global π₁(U)-invariants of
L̄.

Now apply Deligne's global invariant cycle theorem (Théorie de Hodge II,
already cited in this file's own [D] for a different consequence) to the
smooth projective family X → U with smooth projective compactification
X̄ = the resolved total pencil surface: the π₁(U)-invariants of H¹(fibre)
equal the image of restriction H¹(X̄) → H¹(fibre). For a plane
Keller-pair pencil, X̄ is obtained from P² by blowing up the (finitely
many) base/indeterminacy points of the pencil {u = c} — a blow-up of a
rational surface is rational, so H¹(X̄) = 0 automatically (this is not an
extra hypothesis to verify; it is inherited from the source being A²/P²).
Hence the π₁(U)-invariants of L̄ vanish identically, so **any L with
T_c = I at every finite c must be L = 0**.

Consequently, in the one case that matters — the hypothetical
noninvertible Keller pair, where V (hence L_V) is *nonzero* by
construction — condition (c) can never hold, for the full V or for any
nonzero sub-local-system. Section 7's "OPEN" framing therefore
understates the situation: this is not a hard-but-plausible remaining
lemma, it is a target that Deligne's own cited theorem already rules out
whenever V ≠ 0. The note does not mention rationality of the total space
or the global invariant-cycle theorem anywhere, so this tension is
unaddressed rather than resolved.

## Consequence for the research program

This does not invalidate Theorem (1) itself, which is honestly scoped and
does not claim T_c = I. But it means the specific completion strategy this
note sets up — establish trivial local monodromy on (a piece of) V, then
invoke `finite-connection-consumer-low` — is a dead end as formulated,
not an open problem awaiting more monodromy computation. Any viable
continuation must instead exploit *nontrivial* monodromy (e.g. show
nontrivial T_c forces some other finiteness/contradiction not requiring
T_c = I), or must show the relevant compactified surface is *not* rational
for some other reason I have not found, or must abandon this route.

## Minor items (not verdict-affecting)

- Dependency closure: [DS] Prop 0.8 and Thm 0.3 are QUOTED (author states
  the source paper itself leaves most of the proof to the reader); [D]
  4.2.6 complex semisimplicity is a standard, checkable citation.
  `../local-certificates.md` and the two `review-astra` reviews cited as
  reused-unchanged were not re-examined here (out of scope for this pass;
  the assignment was this file and its Section 7 vs. Deligne).
- No numeric/CAS computation appears in this note, so no independent
  oracle script was needed for the D-module argument; the finding above
  is a citation-application check (free-group generator count + Deligne
  4.1/global-invariant statement + rationality of blown-up P²), which I
  verified by hand rather than by script.

## Reviewer priorities from Section 8, addressed

(i)-(iii), (v) checked above, no defect found. (iv) explicitly correct
(global, not local, semisimplicity — Control 2 is right). (vi) (descent of
local ordinariness to algebraic O-coherence, Section 5) is standard
Riemann-Hilbert + singular-support reasoning and is fine as stated.
