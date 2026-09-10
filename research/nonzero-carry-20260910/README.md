# First nonzero-carry classification

10 September 2026. Original unrestricted JC2 remains OPEN. The new results
are AUTHOR PROOFS with exact self-checks, independent review pending.
`PLAN.md` remains the sole live dashboard.

## Outcome

[The paper proof](proof.md), committed as
`34df608dcd8da50ca7c2e1b555780f8ba6dda175`, classifies the prescribed full
high-tail families (beta,deg R)=(9,13),(11,16): both are empty. This is not
an assertion that the first two block equations or all scalar systems are
empty. Explicit polynomial controls satisfy those first two equations with
nonzero carries and fail later full-tail equations.

The new structural statements are:

    W=-(9/(20a_5))*[H^2/L]_+,
    F6=-(L/6)F1,
    Psi5-(7a_7/27)Psi3
       =H(B2 L^2+B1 L+BH H+B0),
    BH-(8/3)B2=5a_5/27 !=0.

They retain the carry and every effective Magnus parameter. When
0<deg H<deg L, distinct degrees force both B2 and BH to vanish, contradicting
the fixed offset. Constant H is retained as the earlier compositional case,
not incorrectly excluded. No generic parameter chart is substituted for the
zero-a_5 branch: the first tails explicitly discharge that branch.

Together with the preceding author proofs, for p=6,q=9 and beta>=4:

    A=D^6+R, D monic, deg D=beta, deg R<3beta/2

cannot satisfy the nonzero forced scalar-tail system. This covers degree R
up to 13 at beta9 and 16 at beta11. It is an all-coefficient remainder-family
result, not a theorem for general p,q or unrestricted JC2. The new proof is
over characteristic-zero fields, including C(z), not an asserted ordinary
universal-ideal identity over nonreduced coefficient rings.

## Executed evidence

From the repository root:

    python research/nonzero-carry-20260910/check_carry.py
    python research/nonzero-carry-20260910/check_series.py

The first uses SymPy 1.14.0 and passed 56 exact assertions: universal
six-block compilation, quotient/remainder identities, the carry-eliminating
identity and fixed offset, denominator audit, and three exact partial
controls. The second uses only the standard library and passed 27 checks
using a direct Laurent coefficient recurrence, a separate finite binomial
oracle, the complete fifth polynomial part, partial controls and the genuine
beta2 scalar survivor. Both were executed in two fresh processes with
byte-identical outputs. Evidence files contain the source SHA-256 hashes.

The beta9 partial control fails at T_19=-153/128. The beta11 partial control
fails at T_23=729/2. Neither is a true scalar survivor. The beta2 control
still has T_1=...=T_10=0,T_11=1/16, as it must. These finite checks support
the written proof; they are not independent mathematical review or a new
original-plane theorem. No previous cluster data or evidence was rerun.

## Next regime and mandatory switch

The next uncovered campaign degrees are 14 (beta9) and 17 (beta11).
They cross 2s=beta, where the fixed quadratic contribution R^2/D^3 gains a
polynomial part. The present first-stratum lemma and carry degree bounds
must not be reused without rederivation. This is a change of expansion
regime, not justification for an assumed universal small-remainder bound.

The existing strategy-guardrail.md in the predecessor packet remains binding.
Only a component satisfying the FULL scalar tails, not an intermediate
quotient identity, triggers the fixed-Magnus Laurent/descent/Kummer test.
There is no such component in the two families settled here, so a descent
analysis of a nonexistent survivor was not performed or claimed.

Do not turn the new result into a claim that repeated remainder exclusion
must terminate at universal scalar emptiness. Known scalar solutions and
the beta2 exact control prevent that. A further attack must retain all newly
polynomial terms, classify actual scalar components, and state any new
connection to original descent explicitly. Before broader promotion, obtain
independent review of this packet and its upstream author-proof dependencies.

## Provenance and repository hygiene

Input main was a3d1f95a22a296c35f8c5836d96034e0524a74e5. Earlier packets,
checks, controls, cluster records and the guardrail are preserved.
The proof uses independently derived binomial expansion, polynomial division,
and degree comparisons with the same-owner preceding tail-block packet.
The canonical-system source arXiv:1406.0886v3 was inspected in HTML for the
scope/existence guardrail; no external code or proof prose was copied.
No historical novelty, independent agent review, Lean build, universal proof,
or future/background computation is asserted.
