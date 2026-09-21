# Trace-regularity discovery handoff

21 September 2026. Author: `trace_regularity_astra`.
Evidence: AUTHOR-PROOF / FALSIFICATION OF A WEAKENED PRODUCER.
Independent review: not yet requested by this worker or completed.

## Exact outcome

The ACTUAL one-missing-prime, residue-one Keller trace-regularity implication
remains OPEN. No polynomial Keller counterexample was constructed.

The retained result is an all-degree hostile control on the whole polynomial
plane, with the same actual finite normalization and trace throughout. The
surface family is old and already reviewed; the new trace, critical-image,
Euler, and weighted-residue calculations are in `proof.md`.

For every `a>=2`, take

    F=(y,x^(a+1)y+x), mu=a+1.

Its full finite normalization has one missing `A1`, residue degree one and
normal index `a`. It has the exact boundary canonical order, free boundary
class group, a globally regular exact source volume, and etaleness at every
retained point over its complete nonproper curve `C={U=0}`. Nevertheless

    Tr(x^a)=-a/U.

The interior critical image

    (a+1)^(a+1) U V^a+a^a=0

is `C*`, disjoint from `C`. Its Euler contribution is zero, so the numerical
row `mu-1=e=a` also holds. Its critical source divisor is principal on the
normalizer, so passing from canonical divisors to divisor classes loses
this same defect. The target product formula balances the finite trace pole
at infinity exactly and gives no contradiction.

The all-index target-weighted residue formula is

    Lambda_a(U^i V^j)=(-1)^(i+1)i!j!/(i+j+1)!
        if j=a(i+1)-1, and zero otherwise.

Thus every target moment of total degree `<=a-2` vanishes, while
`Lambda_a(V^(a-1))=-1/a`. This identifies an exact witness using the full
simultaneous Keller-pair identity, absent from unweighted volume exactness.
No fixed moment cutoff independent of `a` detects the family. No universal
nonzero-moment theorem is proved.

The control has a smooth nonproper line and `mu=a+1`. It is not a model for
the additional R1 equality/cusp hypotheses `mu=2a`. Neither that candidate
nor its conditional two-trace application is refuted.

## Source pin and direct dependencies

Initial/read mathematical base:
`51b82ecfd4c577a14b622ad4ccfa2c08cd68f9e0`.
Refresh before delivery: `277a0a5e499a522afeb804b17b48ea17082a3ff9`.
`git diff --name-only` between those commits returned no changes to the
direct files below. The current endpoint was located using
`scripts/proof_context.py --node C_20260921_CA_TWO_TRACE_ENDPOINT --deps 1`;
it returned that node and its actual-source-interface dependency. The
literal proof and review were then read; the graph label was not used as a
proof substitute.

| Dependency | Git blob at the pin | Use and evidence scope |
| --- | --- | --- |
| `research/source-cross-direction-20260909.md` | `abbd27bbb9799bf0902d10af44582c788dabe533` | Existing complete finite family, including `m=d+1`; reused, not newly claimed |
| `research/source-cross-direction-review-medium.md` | `621195765bd05cf7193fb679c9a6d6c118c44f6a` | Independent review of that family and its exact non-Keller boundary |
| `research/route-A-20260921/CA-663c97d4-astra/02-two-traces-and-pole-order.md` | `aaf17185651227e94df1f8b9e243fb4db92508ff` | Artin/dominant-pole theorem, conditional two-trace endpoint, source shears |
| `research/route-A-20260921/review-CA-c4eafdcd/review.md` | `9c222469eb5b8b198c5d44b75157dbe9f1703747` | Fresh scoped review; corrected residue-degree control retained |
| `research/frontier-global-20260920/C/201-actual-keller-source-interface.md` | `6b172e8fac3217a752b022708681d8a88e5a352f` | Literal source/finite-normalizer passport of the intended Keller theorem |
| `research/frontier-global-20260920/C/202-luna-review-actual-keller-source.md` | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` | Existing independent source-interface review; no new import from its label |
| `research/frontier-prompts-20260921/UNION-CORE/session-residue-1152a77b-a1f7/proof.md` | `7972e1923b97a54eaf27c0b27293733717a26e97` | Existing target-weighted residue necessity; elementary proof rederived in this packet |

No new primary-literature theorem or priority claim is imported. Novelty
of the new control applications is unresolved. The source family, generic
Newton trace method, and weighted-residue necessity are expressly credited.

## Frozen author files and execution

These two files are frozen for fresh review; this handoff is metadata.

| File | Git object hash | SHA-256 |
| --- | --- | --- |
| `proof.md` | `cf700daf8786dd1215e1f7a14e7d5dae94b51d1b` | `55dac5397903aa155699e4ec17f4a9e1eb1c36174e87faced1f22865a9f2d540` |
| `check_controls.py` | `c7166b5e5cbd4c3db84327a74468fd8427824df0` | `1853c3c987b12b3431536ecd36d572ca023a887cb780365a310b7967f7421fd5` |

The exact untracked-file patches from `/dev/null`, produced by
`git diff --no-index -- /dev/null <repo-relative-file>`, have SHA-256:
`proof.md`: `821cc3ef1e88f7492731a993a9c52676181366543eb42adb9119228f4f7ad6f9`;
`check_controls.py`:
`67e66ddaac57cd5ff9beaa8a20d2f7378f195745308d29fa1d16fa81018e409f`.
These and the exact base freeze reproducible review inputs before commit.

Actually executed from `/Users/ert/proj/jc2` on the frozen checker:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/route-A-20260921/trace-regularity-51b82ecf-astra/check_controls.py
```

Exit 0; Python 3.14.6; SymPy 1.14.0. Result:
`PASS_FINITE_NON_KELLER_CONTROLS_ONLY`, 456 assertions and nine rejected
mutations. Coverage: traces/charts for `a=2,...,8`; norms and shears for
`a=2,...,5`, `N=1,2,3`; 150 moment cases for `a=2,...,6`, `i=0,1,2`,
`0<=j<=a(i+1)+1`. The all-parameter proofs are the paper arguments.

The trace oracle uses multiplication matrices in the generic quotient field
algebra, independently of the paper's norm-log expansion. The residue
oracle integrates on the original polynomial plane and takes a Laurent
coefficient, independently of the paper's beta-integral formula. These are
distinct characterizations in ONE author checker, not a separate independent
proof review. Positive Keller, negative non-Keller, and deliberate mutation
controls are included. No full repository gate or Lean build was run.

## Fresh review request and integration boundary

Please reconstruct separately:

1. The finite surface, its entire source open, nonproper curve, and all
   ramification; no curve is omitted merely because its Euler value is zero.
2. The complete field trace, including its retained factor, norm convention,
   source shears, and the finite/infinity divisor and residue calculations.
3. The all-index residue formula, primitive independence, first detecting
   target degree, and the SAME-map Keller primitive which the control lacks.
4. The falsification scope. The full Keller theorem and the stronger R1
   equality sector must remain open; the countercontrol violates their
   indispensable assumptions and refutes only the listed weakened bridge.
5. The checker-to-specification map and every deliberate mutation. Its
   finite range is not a coverage theorem for actual sources.

Recommended sparse integration after review: retain this as a Route A hostile
control and a warning against losing interior critical divisors in a
canonical-class, Euler, or product-formula step. Do not promote the open
two-trace producer or launch a degree-cutoff search from these finite checks.

The next distinct producer would need the global absence of affine critical
divisors, for example through the actual polynomial lifted derivations or
reduced pullbacks, or a source-derived nonzero weighted-residue theorem.
The existing all-moment invisible controls fail different hypotheses; they
cannot be combined with this control to refute a theorem using their
conjunction. No universal producer of that conjunction is supplied here.

This worker changed only this assigned packet directory. It did not edit
PLAN, graph, ledgers, other workers' files, or the immutable target; did not
commit, push, or run remote jobs; and did not label its author work reviewed.
