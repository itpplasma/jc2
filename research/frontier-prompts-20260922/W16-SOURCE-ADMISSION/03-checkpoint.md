# W16 source-admission author checkpoint and receipt

22 September 2026. Author output only. No authoritative status was edited,
and no files were staged, committed, or pushed by this task.

## Result and exact remaining obligation

MODE / RESULT: REPAIR / AUTHOR-PROOF, awaiting fresh independent review.

CLAIM AND SCOPE: On the actual smooth affine `V=X union M`, with
`M=A1_C`, the BGV cyclic base change supplies a global chart plane and
the morphism to `V`. Its actual target pullbacks are polynomials, its
transition has `beta in w C[w]` of unrestricted degree, `n=q+e`, and its
Jacobian is `q*kappa*u^(e-1)` in the order `(c,u)`. Both chart degrees
are positive. Residue degree may be arbitrary; degree one is needed only
for a birational boundary parametrization.

EVIDENCE: `02-proof.md`, exact primary BGV version/hash, six explicit
behavioral controls, and replay of the existing independent W16 oracle.
The geometry is proved in prose; it is not certified by the finite controls.
The packet makes an earlier author-family construction explicit and ready
for a distinct review. It asserts no mathematical novelty.

FIRST GAP WITHIN AUTHOR CLAIM: none identified. The BGV bundle theorem is
an explicit primary-text dependency, used with the same normalized cover.

SURVIVING CONDITIONAL SUFFIX: the chart feeds W16/RL without a new source
ring. A chart-integrality theorem at the actual bidegree would contradict
normality of the original `S` via `u^q=iota_theta(1/x)`.

FIRST REMAINING APPLICATION GAP: prove actual degree coverage, or prove
integrality for the remaining chart degree classes. Singular selected
partial normalizers remain outside this admission argument.

NON-CLAIMS: no Keller source exclusion, no complete inverse, no simultaneous
cap, no globally etale cyclic cover, no arbitrary-data affine-surface
classification, no independent PASS, no proof-graph promotion.

NEXT DISTINCT ACTION: fresh Luna reconstruction of the frozen proof,
separately checking source applicability and the residue-degree removal.

## Frozen review inputs

Intake source: `25afb3792bcba96067ea5f543e84fcc592d90765`.
Review base: `8f0c8a6e4f276f2564ff36f2fa6d4bebd9fa7621`.
Main advanced during authorship by the separate constant-leading `(4,6)`
chart integration. The intervening paths were `PLAN.md`, the proof graph,
route ledger, and two `CHART-gcd2` files. The changed PLAN line was read;
no load-bearing source-admission dependency changed.

The immutable review candidate consists of the following three NEW files,
in this order. This checkpoint receipt is not a mathematical proof input.

| File in this directory | Git blob | SHA-256 |
| --- | --- | --- |
| `01-frontier.md` | `822382fb4bbfbcbcfd1bd026d53ab172083f239f` | `c597a129922b0207b6b16a5ea932b8c2410f36459a3901630ccd9e1036933f1a` |
| `02-proof.md` | `95816a633ef8438ff52539462a2a0e8a1920bacd` | `23ac2dc179638722b92a7cc0518c1126a7b2544251dc91a869d882e2a6dc38e3` |
| `check_controls.py` | `b3acdb95651d96087be8f8ed5ee5ef03a4b40eff` | `26c55640b1ab80c29e7145e16864dd21646ecfd53d9195e7404c08cffb4ccfb0` |

SHA-256 of the concatenated Git new-file patches in that order:
`8017c2b645c426d644c785e6750cd761ad43016b31596bf1a05f9a0f5dbb4bfc`.
Reproduction from repository root:

```sh
for w16_path in \
  research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/01-frontier.md \
  research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/02-proof.md \
  research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/check_controls.py
do
  git diff --no-index -- /dev/null "$w16_path"
done | shasum -a 256
```

The exit code `1` of an individual no-index diff means the new file differs
from `/dev/null`; its patch bytes are the intended input. No unrelated
shared-checkout changes enter this digest.

Additional consumer reads, without re-auditing their unchanged algebra:

| Path | Git blob |
| --- | --- |
| `research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/02-result.md` | `4dd876757519c1f5e355c367ba8dfe21f94a9489` |
| `research/route-A-20260921/CI-37e70a97-astra/review-ci-20260921/review.md` | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` |

The arbitrary-leading consumer's literal chart accepts arbitrary polynomial
`beta`; its proof imposes no beta-degree cutoff. The RL review explicitly
checks that the normal source subfield contains `u^q` even when it does not
contain `u`.

## Exact control specification and runs

Environment: local checkout, Python 3.14.6, SymPy. All decisive identities
are over `Q`. Laurent variables are `(c,u)` and source variables are `(x,y)`.
No modular computation, finite jet truncation, saturation, localization
search, numerical approximation, or degree-cutoff exclusion is used.
The declared localizations are `u!=0` for the source-coordinate expression
and the unit locus `1+t!=0` for the example unit-root equation.

`python3 research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/check_controls.py`
completed with exit 0 and the following output:

```text
retained branch and boundary unit-root identities: PASS
actual quadric carrier; regular target is not Keller: PASS
normal-order control retains its interior critical factor: PASS
high-degree beta and distinct boundary valuations: PASS
polynomiality and coefficient-ring mutations: PASS
birational boundary does not force coprime degrees: PASS
```

The carrier control is the smooth quadric `z^2-z=P*Q` for
`P=y,Q=x^2*y-x,z=x*y`. It is the finite normalization: `z` is integral,
the quadric is smooth, and the fields agree by `x=z/P,y=P` where `P!=0`.
The source open is the quadric minus `M={P=0,z=1}`. Its inverse formulas
are `x=z/P` on `P!=0` and `x=Q/(z-1)` on `z!=1`, with `y=P`; they agree
by the quadric equation and cover the asserted open. The global chart
`(P,Q,z)=(u+c*u^2,c,1+c*u)` maps `u=0` onto the actual `M`.
Its Jacobian `-1-2*c*u` shows exactly where the Keller hypothesis fails.

The high-degree-beta example is a Laurent-chart and coordinate-change
control only; this run does not certify a corresponding affine sphere-like
surface. The identity-Keller mutation has a monomial chart Jacobian but
nonregular source-coordinate pullback `x=u^(-2)`, so it is outside the
source-admission hypotheses. The rational coefficient example `(c+u)/c`
shows why the explicit Laurent-polynomial coefficient ring matters when
using a generic `u` valuation to infer global regularity.

Two existing checks were also replayed with exit 0:

```text
python3 research/unblock-round-20260920/torsion/workers-20260921/ONE-PRIME-monomial-jacobian/review-independent-20260921-75bb5782/independent_oracle.py
  independent chart transport: PASS
  independent local deck invariance/order: PASS
  independent contracting mutation outside class: PASS

python3 research/unblock-round-20260920/torsion/workers-20260921/ONE-PRIME-monomial-jacobian/controls.py
  ALL CONTROLS PASSED
```

These are replays of existing behavioral checks, not a new independent review
of the source-admission proof. Their extra deck calculations are not used
as premises here.

## Repository checks and limits

`python3 scripts/check_evidence_consistency.py`: exit 0, zero errors,
two exploratory warnings (`AUDIT_20260920_EXACT_CONTROLS` and
`UNBLOCK_20260920_COVER_RANK_DEFICIT` lack frozen PASS entries).

`python3 scripts/drift_check.py`: exit 1. The reported failures concern
pre-existing missing graph files, four absent review fields, unregistered
citations in `docs/c-topology-provenance.md`, AGENTS routing markers, and
deprecated vocabulary in AGENTS/PLAN/research-workflow. None names this
new packet. These adjacent issues were left to the controller.

`git diff --no-index --check -- /dev/null .../02-proof.md` produced no
whitespace diagnostics (exit 1 for the new-file diff). Ordinary scoped
`git diff --check` also produced no diagnostics but does not inspect
untracked contents; it is not cited as a test of these new files.

The full repository gate was not run by this author. Its entry point also
runs shared checkers and builds the proof map, so the coordinator owns that
integration check. No Lean run or formal source theorem is claimed.
