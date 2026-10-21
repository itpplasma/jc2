Read base: 3d36234b3e951ed398cc4c7fac2bf6577b51497f.
Verdict: MU4 ALREADY KNOWN — Domrina 1999, Theorem p.386; Domrina 2000, Theorem p.1.

Directory: research/experiments/source-first/mu4-exclusion-20261021/

VERIFIED: Read the unrestricted primary theorem in Domrina's 1999 announcement,
Mathematical Notes 65, 386–389, DOI [10.1007/BF02675082](https://doi.org/10.1007/BF02675082).
The general companion is Izvestiya: Mathematics 64:1 (2000), 1–33,
DOI [10.1070/IM2000v064n01ABEH000273](https://doi.org/10.1070/IM2000v064n01ABEH000273).
Its fresh PDF retrieval failed; its theorem was already recorded as AUDIT-DOM00-T1.
The actual Keller source satisfies the theorem's hypotheses exactly: sheets=μ.
No one-dicritical assumption is needed. Steps 1–2 are therefore bypassed.

VERIFIED BEFORE/AFTER: unchanged relative to the full repository literature;
μ=4 was already excluded. PLAN.md's μ≥4 row omits that existing exclusion.
Live graph, archived graph c63b7036 and four archived packets were searched.
The archived Domrina review already rejects this rediscovery as novel.

VERIFIED degree-five screen: seven coarse marked meridian signatures,
four nonidentity cycle types, and four group classes pass fixed normal generation.
These are projections, not complete boundary configurations or source realizations.
36 exact controls/combinatorial checks passed, including positive automorphisms,
non-Keller degree-four/five maps and deliberate mutations.

VERIFIED literature finding: Żołądek, Topology 47 (2008), 431–469,
[10.1016/j.top.2008.04.001](https://doi.org/10.1016/j.top.2008.04.001), reports μ≤5 invertibility in the publisher abstract.
BGV independently cites Theorem 6.12 for this bound; this attribution is archived too.
Accepting that published theorem leaves zero μ=5 Keller configurations.
HYPOTHESIS pending source audit: its theorem-body scope and proof dependencies
were not checked here; the separately criticized 4.10/4.12 argument must be distinguished.
No new μ≥6 theorem or full-proof audit is claimed.

Files: result.md; retrieval-notes.md; check.py/checks.json;
source_audit.py/source-audit.json; archive_audit.py/archive-audit.json; freeze.json.
All eight payload hashes are in freeze.json. Key SHA256 values:
result.md: d7ac1f694bb26e6add4cca668c3fbc40ae80105d86dd1a64098616541e203035
check.py: 3bed85c21d425dceb0c08459121aa3945a1b238d95e279764b20cfb093065df5
source_audit.py: 09819923aeb8b2ba2e671bccc0ae3655acec5f959a361b668dd51b734b27e036
archive_audit.py: 563da3b760a06bc99ad4095e19c9ea8a95578fbb467efbb168d5fbd0699bfa71
freeze.json: 3f6b183d87e4a10069b23adb00805efe3a405b5108329084d2b4b822a6e66836

Re-run from /Users/ert/proj/jc2:
```sh
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/mu4-exclusion-20261021/check.py
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/mu4-exclusion-20261021/archive_audit.py
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/mu4-exclusion-20261021/source_audit.py
```
The last command needs network access; PDFs are processed in memory without saving.

First unproved implication for a new direct μ=5 argument: the full same-source
Keller conjunction forces incompatibility of every surviving coarse profile.
The finite numerical/group screen does not prove it or bound all boundary data.
Recommended next step: reconcile the stale μ=4 dashboard, then read Żołądek 6.12
and audit its dependencies before scheduling any μ=5 proof work.
No commits, shared-file edits, delegation, cluster work or PDF disk writes.
