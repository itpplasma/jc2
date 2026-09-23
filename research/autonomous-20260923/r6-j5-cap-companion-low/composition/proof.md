# Full actual (4,10), I=1, j=5 source-sector exclusion

23 September 2026. **AUTHOR-PROOF composition; fresh independent review required.**
No authoritative status is changed by this packet.

## Theorem and carrier

There is no actual plane polynomial Keller map over C whose complete
reduced nonproper divisor D is nonempty and irreducible, has birational
polynomial normalization A1 -> D of degrees (4,10), intrinsic finite
excess I=1, and first odd literal infinity exponent j=5. Equivalently,
the literal marked two-pair end is C_(2,15)(T(2,5)). This excludes the
whole j=5 sector, with no assumed bound on the normal index e.

Keep R=C[P,Q] inside S=C[x,y], its actual finite normalizer Y, the original
open plane X=Spec S, and complete missing support. The polynomials p(t),
q(t) of degrees (4,10) parametrize D; they are not the Keller outputs P,Q.
All source entrance and cap hypotheses are those of the reviewed
actual-source interface, including C/126 and C/287, with the original
retained labels and connector frame. No surrogate source is substituted.

## Exact reviewed inputs

1. Source entrance: `research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`,
   sections 0--3, especially (9), with its
   `review-luna-full-8037da93/review.md`, scope PASS for 01. For I=1
   and a finite multibranch point, the theorem has explicitly no coprime
   coordinate-degree hypothesis. It supplies mu=2e, e>=2, smooth Y,
   one residue-one missing M=A1, and a finite cusp of type (2,2e-1).
   A failure of a later composition in that review does not revoke 01.
2. C410: `research/coord-20260922/bl2-r6b-410-cusp-ceiling/proof.md`,
   independently reviewed in
   `research/coord-20260922/bl3-review-c410-cusp-ceiling/review.md`.
   The incoming Opus review gives INDEPENDENT-PASS-WITH-SCOPE for every
   birational polynomial (4,10) curve: a finite cusp (2,n) satisfies
   n<=11 when j>=5. It separately checks the degree-free source entrance.
3. All-level low indices:
   `research/coord-20260922/bb3-r6b-lemma-w-all-types/review-opus/review.md`,
   claim (3) and section 3, gives INDEPENDENT-PASS-WITH-SCOPE for the
   actual complete irreducible A1-normalized (4,10), I=1 source with
   e<=4 at every end level. The review's supplied repair R1 is part of
   this scope. It does not consume author-level Lemma W as a theorem.
4. The new literal j=5 cap exclusion:
   `research/autonomous-20260923/r6-j5-cap-companion-low/proof.md`, with
   `review-luna/review.md` in that directory, gives
   INDEPENDENT-PASS-WITH-SCOPE for every such finite-multibranch source
   with 4 not dividing e. In particular it excludes e=5 and e=6.
   Its proof used neither C410 nor this composition, so there is no cycle.
5. The all-unibranch case:
   `research/frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/node-free-exclusion.md`,
   with `review-node-free-694ae756/review.md`, excludes a nonempty
   complete irreducible A1-normalized nonproper divisor unibranch at
   every finite point, without a degree or infinity restriction.

The manifest pins the exact bytes of these proofs and reviews. Old
AUTHOR-PROOF headers on independently reviewed source files are not used
as evidence; the separately identified scoped reviews are the evidence.

## Notation and adapter check

Choose the literal formal parameter u=q^(-1/10) at the unique normalized
end. The expansion is

    p=u^(-4) sum_(i>=0) a_i u^i, a_0!=0.

Thus C410's definition p=sum a_i q^((4-i)/10) is identical to CAP-SI's
definition. The first odd i with a_i!=0 is j. In the present theorem
j=5, so a_1=a_3=0 and a_5!=0, meeting C410's j>=5 hypothesis. A root
of unity choice rescales coefficients without changing their vanishing.
The normalization is birational and p,q are polynomial of exact degrees
four and ten, exactly as required by C410. Since gcd(2,5)=1, CAP-SI
recognizes the two-pair cable with a=20-j=15.

Use n_cusp for the finite cusp exponent. The source entrance gives
n_cusp=2e-1, while C410 denotes that exponent by N. It is not the
cable fibre-cycle degree N=e/gcd(e,8), and not a multibranch-point count.
Both imported theorems apply to the same finite analytic branch of the
same D, parametrized by this birational normalization. No infinity
exponent is being identified with a finite cusp exponent.

## Proof and exhaustive split

If D is unibranch at every finite point, input 5 excludes it. Otherwise
input 1 applies to a finite multibranch point and supplies e>=2 and the
finite cusp (2,2e-1). By the adapter just checked, input 2 yields

    2e-1 <= 11, hence 2 <= e <= 6.

This is a reviewed algebraic bound for all such curves, not a bounded
search assumption. Inputs 3 and 4 exhaust the integers:

- e=2,3,4: the reviewed all-level (4,10), I=1 low-index theorem applies;
- e=5,6: the separately Luna-reviewed literal j=5 cap theorem applies.

Each alternative is impossible, proving the theorem. In particular
there is no residual e divisible by four: the only such value under
the proved cutoff is e=4, already covered by input 3. No independent
cap claim for e=8 or any higher multiple of four is needed.

## Scope, novelty and controls

The new deliverable is the exact-source composition of existing scoped
reviews: the C410 ceiling removes the unbounded multiples-of-four gap
left explicitly open by the cap theorem. It retires only the actual
j=5/a=15 sector, not generic j=1, other special levels, other degree
profiles, I>=2, reducible support, or unrestricted JC2. Abstract cap or
scalar-ledger controls do not possess the full plane-source entrance;
no source-realization assertion is made.

The decisive plane-specific inputs are the polynomial plane-curve cusp
bound and the actual S3 cap/companion assembly. The three-dimensional
control in docs/control-normalization.md has neither this plane divisor
normalization contract nor an S3 source boundary; no implication of
invertibility for that control follows.

First bad bridge found: none at author level. Fresh review must check
that all five input scopes match, particularly the cusp and infinity
notation and the finite-multibranch versus all-unibranch split.
No computation is required beyond the displayed exact inequalities.
