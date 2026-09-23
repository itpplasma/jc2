# Full generic (4,10), I=1 source-sector exclusion

23 September 2026. **AUTHOR-PROOF composition; fresh review required.**
No authoritative status is changed by this packet.

## Claim and original carrier

There is no actual plane polynomial Keller map over C whose complete
reduced nonproper divisor D is nonempty and irreducible, has birational
polynomial normalization A1 -> D of exact coordinate degrees (4,10),
intrinsic finite excess I=1, and first odd literal infinity exponent
j=1. This is the generic (4,10) sector, with marked end
C_(2,19)(T(2,5)). No upper bound on the normal index is assumed.

Keep R=C[P,Q] inside S=C[x,y], its actual finite normalizer Y, the
original open plane X=Spec S, and all original retained and missing
labels in one connector frame. The full actual-source C/126 and C/287
interfaces are retained. Lowercase p(t),q(t) parametrize the target
divisor D; they are not the Keller coordinates P,Q. Intrinsic I is
the sum of mult(beta)-1 over all finite analytic branches beta.

## Reviewed inputs and their exact match

1. The contact-unrestricted source entrance is
   `research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`,
   sections 0--3, with `review-luna-full-8037da93/review.md` in that
   directory. Its 01 scope is PASS-WITH-SCOPE: for complete irreducible
   A1-normalized D, I=1 and a finite multibranch point, it gives e>=2,
   mu=2e, smooth Y, one residue-one missing M=A1 of normal index e,
   and an isolated finite cusp (2,2e-1). There is explicitly no coprime
   coordinate-degree hypothesis. The review's failed later composition
   is not used, and does not revoke the 01 source theorem.
2. Theorem C410 is
   `research/coord-20260922/bl2-r6b-410-cusp-ceiling/proof.md`, with
   fresh independent review
   `research/coord-20260922/bl3-review-c410-cusp-ceiling/review.md`.
   Its INDEPENDENT-PASS-WITH-SCOPE gives n<=17 for any finite cusp
   (2,n) of a birational polynomial (4,10) curve. This bound applies
   at every infinity level, in particular j=1. The review's section 3
   independently checks the degree-free source entrance in input 1.
3. The all-level low-index theorem is claim (3), section 3, of
   `research/coord-20260922/bb3-r6b-lemma-w-all-types/review-opus/review.md`.
   It gives INDEPENDENT-PASS-WITH-SCOPE for the actual complete
   irreducible A1-normalized (4,10), I=1 source at e<=4. Its explicit
   repair R1 and reviewed CAP-SI application are included. It does not
   use the author-level Lemma W as a proved theorem. The level a=19
   is within its exact reviewed range of all odd a from 1 to 19.
4. The new high-index marked-cap theorem is `../proof.md`, with
   `../review-luna/review.md`. Its fresh Luna
   INDEPENDENT-PASS-WITH-SCOPE excludes the actual finite-multibranch
   (4,10), I=1, literal j=1/a=19 source at every e=5,...,9. This
   theorem recomputes B=12 and the exact outer slope h0=d and proves
   the e=9 fibre-shift obstruction. It uses no cusp ceiling or this
   composition, so the dependency is acyclic.
5. The all-unibranch alternative is excluded by
   `research/frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/node-free-exclusion.md`,
   with `review-node-free-694ae756/review.md` in that directory. Its
   independently reviewed scope is precisely nonempty complete
   irreducible A1-normalized D unibranch at every finite point. There
   is no degree-frame or infinity-level restriction in that theorem.

The accompanying manifest pins these exact proof and review bytes to a
stable source revision. Historical author-status headers in the proof
files are not being promoted; the named independent reviews supply
the evidence used here.

## Infinity and cusp notation

Choose the literal formal parameter u=q^(-1/10) at the unique normalized
end. Write p=u^(-4) sum_i a_i u^i, a_0!=0. This equals C410's
p=sum_i a_i q^((4-i)/10), and it is also CAP-SI's literal frame.
Thus j=1 means a_1!=0 in both the sector definition and the cap
theorem. Choosing a different tenth root only rescales coefficients
and does not change which vanish. CAP-SI uses m=2,(r,s)=(2,5), so
gcd(2,j)=1 and a=2*2*5-j=19, exactly the input of theorem 4.

The finite cusp exponent n_cusp=2e-1 is C410's symbol N. It is not
the cable fibre degree N=e/gcd(e,12), nor an infinity exponent or
number of multibranch points. The source entrance and C410 concern
the same finite analytic branch of the same D under its birational
polynomial normalization. In particular C(p,q)=C(t), deg p=4 and
deg q=10 give precisely C410's algebraic hypotheses.

## Exhaustive proof

If D is unibranch at every finite point, input 5 excludes it.
Otherwise choose a finite multibranch point. Input 1 gives e>=2
and a finite cusp (2,2e-1). Input 2 then gives

    2e-1 <= 17, hence 2 <= e <= 9.

This is the reviewed bound for all such polynomial curves, rather
than a cutoff inferred from a search. Inputs 3 and 4 exhaust this
interval: e=2,3,4 are excluded by the all-level theorem, and
e=5,6,7,8,9 by the fresh Luna-reviewed generic marked-cap theorem.
Both alternatives are impossible, proving the claim.

## Scope and controls

The new implication is the full-sector composition: the reviewed
cusp ceiling removes all e>=10 left outside the cap theorem's finite
scope. No theorem about abstract caps at those indices is needed.
There is no new calculation beyond the displayed exact inequality.

This closes only the actual generic j=1/a=19, degree-(4,10), I=1
sector. Other infinity levels, other degree profiles, I>=2, reducible
support and unrestricted JC2 are not claims of this packet. Separate
reviewed special-sector exclusions may be combined by the controller,
but no classification of all possible j is being silently imported.

The decisive plane-specific inputs are the algebraic cusp bound on
the same plane curve and the actual source S3 used in the cap theorem.
The three-dimensional control in docs/control-normalization.md has
neither this plane-divisor contract nor an S3 source boundary.
No dimension-free invertibility inference follows.

First bad bridge found: none at author level. Fresh review must check
the exact source entrance, finite-multibranch versus all-unibranch
split, identification of both exponents, and complete interval coverage.
