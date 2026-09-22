# W16 degree coverage: the leading coefficients can have a single zero

22 September 2026. GPT-6 Astra, author only. Source revision
`2fe2dca8281ace8e30327e7a5cc9634962337cf3` on shared main.
Mode: REPAIR / depth on the source degree implication after reviewed W16
admission. No authoritative files, commits, or pushes are assigned here.

## Exact task and result boundary

For the actual admitted chart, prove `u` integral over its literal target
ring `C[A_ch,B_ch]`, or force its degrees into a reviewed exclusion class.
Keep the original `R=C[P,Q] subset S=C[x,y]`, actual finite normalization,
selected smooth partial open, and source-coordinate substitution.

The unrestricted implication is not proved in this packet. The proved
reduction is more specific than arbitrary nonconstant leading coefficients:
a legal generic LINEAR choice of source fibration makes them exactly
`u^(nd),u^(nN)`, up to constants. It also gives `deg beta<n+q`, an exact
upper bound on the two boundary degrees, and a constrained first common-power
face at the sole possible coefficient pole `u=0`. The monomial Jacobian also
forces two nonlinear remainders to interact before an explicit weight cutoff;
their Jacobian equals a Laurent unit modulo a power of the common face.

The first surviving residual is recorded in `02-result.md` as a quantified
Laurent coefficient problem. A source polynomial control with ordinary
degrees `(8,12)` attains the boundary bound and the first common-power face
exactly; its missing hypothesis is the monomial Jacobian. Thus an argument
using only the new bounds and that face cannot finish the task.

## Established inputs and scope subtraction

* Reviewed W16 admission: a selected actual smooth affine partial open
  `X union M`, `M=A1`, gives the global polynomial chart at arbitrary
  residue degree, `n=q+e`, and `J_(c,u)=q*kappa*u^(e-1)`.
* Reviewed arbitrary-leading coprime integrality, legal prime-degree descent,
  and constant-leading `(4,6)/(6,4)` integrality remain available. These
  theorems are not re-proved or re-audited here.
* The first missing implication is actual degree coverage, not the source
  entrance or a marked-cap application. No closed Stein/cap class is reopened.

New information beyond the controls: the fibration can be reselected on
the SAME actual partial open so that source total degree, chart leading
order, and the negative Jacobian exponent in a single Laurent coefficient
ring are tied together. General chart controls do not supply this choice.

Consumer: W16/RL and a prospective uniform leading-coefficient/approximate-root
argument preserving the literal target ring. First checkpoint: remove
arbitrary leading-factor roots by a legitimate source map. Next checkpoint:
determine whether the first common-power face can be promoted to a lawful
polynomial factorization or forces a nonmonomial Jacobian term.

Failure criteria: a generic pole projection fails to be the same-source
BGV fibration; a source regular function violates the proposed degree bound;
or the claimed first-face restrictions fail on an exact source polynomial
control. The first two are handled by proofs; the third is sharp on the
control rather than contradictory.

Forbidden shortcuts: a birational boundary implies coprime chart degrees;
a `J=0` common-power face implies `J=0` for the full pair; a polynomial
approximate root is automatically a polynomial coordinate; or scaling
`c` by a power of `u` preserves a polynomial generated ring in both directions.

## Frozen dependencies

Git blobs of the worktree files read at intake:

| Path | Blob |
| --- | --- |
| `PLAN.md` | `6730e0c01cd0b037d26a5e6e210a52dcd3bbaa9a` |
| `docs/agent/research-workflow.md` | `d76ff0734e362a636accd18d554cd422177c0a4d` |
| `research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/02-proof.md` | `c2a2f44e0ef13b9f552980d4b1ff39bb35ad0958` |
| `research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/review-luna-20260922/review.md` | `dda061806cd7b76e69682b3e6f1dd7413ddaa5c3` |
| `research/unblock-round-20260920/torsion/workers-20260921/CHART-gcd2/02-result.md` | `d7cc1427f6e3c741b8e31afdda7243da005bcfb8` |
| `research/unblock-round-20260920/torsion/workers-20260921/CHART-gcd2/review-luna-20260922/review.md` | `31cf769f249bf058038186544b93bd38bc482192` |
| `research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/02-result.md` | `4dd876757519c1f5e355c367ba8dfe21f94a9489` |
| `research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/review-luna-20260922/followup-review.md` | `c9ea69a5bfae59fff1f1c6381b38311920753937` |
| `research/unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md` | `573706a21bfc5f6e89ec652bebf0b94db2ff3a23` |
| `research/literature/bgv-2026-endomorphisms-dossier.md` | `acc3674bdce721b40bf807d64652a43c1327c39b` |

Primary geometric input: BGV Lemma 11.1 and Theorem 11.2(1),(3),
[arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1), printed pp. 51--54,
read at statement/proof level in the source-admission task. The PDF hash is
`814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`.
Lemma 11.1 extends every source coordinate projection, not just an abstract
chosen fibration. This is the additional scope used in the coordinate choice.

Main advanced during authorship to
`db742325e9aafb8d3ee9538f9d1d1e9871fe3cdf`, integrating the selected-prime
coverage audit. Its refreshed PLAN confirms degree coverage as this task;
the mathematical dependencies above are unchanged. The new coverage audit
removes affineness and the reduced `A1` predicate as separate selection
burdens, while retaining smoothness. This packet still states the admitted
smooth partial-open hypothesis explicitly and does not claim a new selection
theorem. Exact freeze data and unrun checks are in `03-checkpoint.md`.

Independent review is still required for the new source-coordinate choice,
boundary bound, constrained Laurent-face lemma, and nonlinear-remainder
obstruction. The existing independent admission review does not certify
these new claims. No fresh degree-exclusion literature is imported.
