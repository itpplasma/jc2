# Independent review of the m=7 CAP repair

25 September 2026. **VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`).

## Frozen object and provenance

Reviewed `../result-v2.md`, SHA-256
`19117306e947c4c02004f78b0e546c8f882d10cc52eff1a65156f40e22d9e69b`,
against the original result and the prior Luna Max repair request. The frozen
base is `286aa91d74e69f8725c4f5f8ad7f40e85d690210`. I checked all 36 input
pins against that historical commit; all match. In the current shared
checkout 35/36 pins match; the only later mismatch is `docs/proof-graph.yaml`,
so I read that pin from the frozen base and did not use the current appended
graph as evidence. The unchanged prior review digest is
`2934e7ce14633917bab54c412e984aea1a1112cef62a9802f71b4829435135ca` and
matches its freeze. The original result remains unchanged.

The supplied `minimal.patch` is one hunk, limited to the m=7 CAP paragraph.
A direct line comparison of original and v2 finds no other changed hunk. The
candidate's recorded digest matches the reviewed bytes.

## M=7 CAP scope

The repaired formula now indexes its sum by actual primes over `Γ₃` that are
both missing and have `a_B>0`. This matches the CAP source scope. The baseline
4 is accounted for by the two actual missing `M_i`, each with `a=1`, residue
degree 1, and `n_P(Γ_i)=2`; each further positive-valuation missing prime
adds the displayed nonnegative term. The prose explicitly excludes retained
primes, including the marked `B_i`, and disclaims control of nonpositive
missing valuations, retained-prime residuals, and any upper bound for `C(P)`.
The first-gap/nonclaims note likewise says the CAP information applies only to
positive-valuation missing primes. I find no downstream M=7 claim that applies
this CAP sum to retained primes or to nonpositive-valuation primes.

The complete per-prime degree identity remains separately quantified over
every actual `B`: `δ_B d_i=3I_{iB}+T_{iB}`. Its `T` still contains all
retained-source, other missing-prime, and exceptional/resolution contributions,
and its degree bound still grows with `δ_B`. The corrected CAP statement is
not used to cap that full residual. The exact common line scheme remains a
common-support statement only; it does not erase either individual off-line
divisor. The Wronskian/transverse identity retains the full correction terms
and finite-point scope, with no claimed bound at conductor or infinity. These
limits agree with the pinned m=7 incidence and CAP reviews.

## M=9 and preserved nonclaims

The m=9 bookkeeping preserves the source distinction: `M_i` are missing,
while each marked `B_i` is retained with generic coefficient 1, local
intersection 1, pointwise ramification 3, and `δ_{B_i}≥3`. The two `B_i` may
be equal or distinct. The complete root/contact identities retain every root
multiplicity and retained, missing, and exceptional divisor term. The RH
ledger retains finite, singular-target, boundary, and infinity contributions;
its displayed remainders are nonnegative in both configurations, so it does
not exclude either one.

The conditional `μ≥24` argument and the boundary-neighbor/tree estimates are
correctly confined to missing/boundary primes. They do not transfer to retained
`B_i`. The resulting generic-degree lower bounds 3 (one shared retained prime)
and 6 (two retained primes) are lower bounds only. Degree-three curve profiles
remain compatibility controls, not actual normalizer realizations. The first
gaps, narrowed disposition, reopening conditions, and nonclaims consistently
leave both endpoints open and claim no arbitrary-source coverage, coincident
image conclusion, source construction/counterexample, or JC2 conclusion.

## Surviving scope

The CAP-index defect is repaired. The prior review's other scoped claims and
limitations survive; no new source-valid upper bound or endpoint exclusion is
provided. **Disposition remains NARROWED, not parent-closed.** The first m=7
gap remains a same-source bound controlling the full `T_{iB}` with all signs,
components, conductor terms, and infinity included. The first m=9 gap remains
the actual relation and complete residue/contact data for the marked primes,
with every actual prime and infinity contribution retained.
