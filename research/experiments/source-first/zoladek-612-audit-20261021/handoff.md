# Handoff: Żołądek Theorem 6.12

Read base revision: 2eab580601743944471ea9bc620d87e8c191556b.
Owned directory: research/experiments/source-first/zoladek-612-audit-20261021/.

Verdict: UNREADABLE (VERIFIED access/read-depth limitation).

VERIFIED: The [publisher abstract](https://doi.org/10.1016/j.top.2008.04.001)
asserts geometric-degree μ≤5 invertibility.
[BGV160](https://www.ihes.fr/~/gabber/BGV160.pdf), p.15, explicitly cites Theorem 6.12 for degrees 2–5.
The theorem body, exact quotation, theorem page and proof dependencies could
not be obtained. This audit neither accepts nor refutes the μ=5 exclusion.

VERIFIED: Published criticism by Valqui–Guccione–Guccione,
Journal of Algebra 471 (2017), 13–74, p.15,
[doi:10.1016/j.jalgebra.2016.08.039](https://doi.org/10.1016/j.jalgebra.2016.08.039), identifies the unproved inclusion in
Lemma 4.10 and its use by Theorem 4.12. It does not identify a dependency
of Theorem 6.12. No accepted literature-registry entry is proposed.

VERIFIED: BEFORE/AFTER surviving hypothetical Keller class: unchanged.
The live and archived graphs, literature registry and literature table were
searched. The earlier criticism and μ≤5 citation were already recorded.

VERIFIED: 61 exact checks pass, including positive automorphisms, negative
and mutated controls. The separate μ=6 projection has 13 marked nontrivial
meridian signatures; seven of SymPy's 16 transitive actions pass generation
by fixed-point elements. Catalogue completeness is imported; no geometric
realization or additional Keller exclusion follows. Domrina's freshly read
[1999 outline](https://doi.org/10.1007/BF02675082) uses degree-four diagram and canonical-divisor contradictions;
Żołądek's μ=5 mechanism remains unread.

VERIFIED files and SHA256 (all other evidence and scripts: freeze.json):

- result.md: c7f8a112300fecb1693397966646e4db96d9e5c6af6b62d8fab3dc8414eb68f3
- check.py: efb481ca8622d25fda2f78b94434cf53cfca69f19313a6ac4b701dd043267aea
- archive_audit.py: c32741e94c823d8e35fa514e5b122247f6422b22c815589179a38aaccf07999f
- freeze.json: 5ae0d682ee0b4f938860f61f08cc8af56a06f0d4cefa2285bc367683096a7a40

Re-run from /Users/ert/proj/jc2:

```sh
.venv/bin/python -B research/experiments/source-first/zoladek-612-audit-20261021/freeze.py --verify
.venv/bin/python -B research/experiments/source-first/zoladek-612-audit-20261021/check.py
.venv/bin/python -B research/experiments/source-first/zoladek-612-audit-20261021/archive_audit.py
```
Run the manifest verifier before regenerating outputs; later controller edits
may change the archive recheck's recorded source hashes.

HYPOTHESIS — first unproved implication: Theorem 6.12 proves μ=5 exclusion
without the criticized 4.10/4.12 chain, or that chain has an adequate repair.
Recommended next step: obtain the actual 2008 article body, then trace 6.12
and its μ=5 specialization before promoting the bound. No delegation,
shared-file edits, Git mutations or external messages were performed.
