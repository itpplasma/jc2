# Finite-complement obstruction freeze and receipt

22 September 2026. **AUTHOR-PROOF; independent mathematical review pending.**
Base commit: `0ce464e80ac210e7d4d30244b19a061a627f4cc8`.
Only the new `full-source-extension/` directory was written by this worker.
No authoritative edit, staging, commit, push, or self-review was performed.

## Frozen evidence

| File | SHA-256 |
|---|---|
| `proof.md` | `7148773ca7d8f97d6db04300b59b2b9e66d106c356998984381f1ec7835c57f1` |
| `check_extension.py` | `03cc056cc2db81f87ab64a73dc32e7dc7d539f7dcb24241ecb496f7c2a4f03e9` |

Combined new-file binary patch SHA-256:
`05359e97caf999c46e55708a93fc339871dc7d6f93da3015b278b87192c3034c`.
This concatenates `git diff --no-index --binary -- /dev/null PATH` for
the proof and checker in that order, from the repository root, with
relative prefix
`research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/full-source-extension/`.
This receipt is excluded from its own digest.

The input pins are:

| Input | SHA-256 |
|---|---|
| `../nine-sheet-control.md` | `3e1ada7da3d826cfde8442cfc06902e82fbcd08badffb8ce139d6fe26935cd2a` |
| `../review-nine-sheet-luna-20260922/review.md` | `cc60a1c15aa3b758781fe2ddab58557a3cbefca5e654937131989deada511461` |
| `docs/literature-statements.yaml`, using only `NORI83-P327` | `51bafbbf29cf2d227b38107fe7a8ffa0df5c32c35c84133215ee2e8ba445551a` |

Nori's primary scan, retrieved and reread at Proposition 3.27 and its
proof on printed pages 330--331, has SHA-256
`1b848c19dcaaa016ff8070a7843cfd89db70cbbec3ce13cd9de080074739cc45`.
Source:
[Nori, Ann. Sci. ENS 16 (1983), 305--344](https://www.numdam.org/article/ASENS_1983_4_16_2_305_0.pdf).
This matches the existing imported scan pin. No new literature status
was written. The finite census below is derived directly from the frozen
polynomials and does not depend on the separate finite-data worker's
unreviewed output.

## Frontier result

**Mode:** FALSIFY the proposed extension of the reviewed end control.

**Terminal question:** Does its same labelled representation of
`pi_1(E(C_(4,23)(T(3,4))))` extend along the literal end inclusion into
`pi_1(C^2\C)` for the frozen polynomial curve?

**New information:** An exact off-diagonal calculation proves that the
entire finite curve has 45 ordinary nodes. Fourteen actual rational
infinity blowups, with full boundary flags, give strict self-intersection
92 and transverse boundary contact. Nori's strict margin is therefore
`92-2*45=2`, on the actual compactification, not a numerical model.

**Conclusion:** The full affine complement group is `Z`, and its based
end map is linking number. It kills the exact fixed word
`m_0*m_1^(-4)=x*y^(-1)*t^(-4)`. The frozen representation sends that word
to `(0 1 5 6 3)`, so it does not extend. No independent rewhiskering,
change of action, or replacement source occurs.

**First gap:** None for this factorization question, subject to independent
review of the new explicit adapter. A node-by-node expression of this
global kernel word as a product of individual van Kampen relators has not
been constructed; the proof instead supplies the entire based end map
using Nori and the actual compactification. It does not label the word as
one local node relation.

**Surviving input:** The nine-sheet end-action and cap/framing control
remains valid at its reviewed end-only scope. Its extension to this
finite curve is excluded; no local source orbits, Euler ledger, or Keller
coframe can be assigned to that nonexistent extension.

**Reusable implication:** Under an actual nodal compactification with
the strict Nori margin, extension of any based end action is equivalent
to factorization through linking number. This is an explicit application
of an imported theorem, not a new universal Nori statement.

**Coverage boundary:** Non-nodal finite curves and failure of strict
positivity are outside this criterion. No arbitrary special-infinity
closure, complete source classification, or unrestricted JC2 result is
claimed. The next distinct research action would need a genuine
uncovered source class, not more end calculations for this control.

## Exact execution

Command from `/Users/ert/proj/jc2`:

```sh
python3 research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/full-source-extension/check_extension.py
```

Exit status `0`. Captured output:

```text
Python 3.14.6; SymPy 1.14.0; exact QQ arithmetic
PASS: finite birational immersion; no zero-parameter off-diagonal pair
PASS: degree-18 squarefree ratio polynomial; all excluded factors are units
PASS: degree-18 squarefree t^5 resultant; 90 ordered pairs; no triple images
PASS: independent original-tangent wedge gcd; exactly 45 ordinary nodes
INFINITY MULTIPLICITIES: [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1, 1, 1, 1]
PASS: 14 actual blowups, full boundary flags, terminal smooth transverse chart
GEOMETRY: degree=16, delta_infty=60, Ctilde^2=92, nodes=45, Nori margin=2
FIXED KERNEL WORD: m0*t^(-4); frozen image cycles=[(0, 1, 5, 6, 3), (2,), (4,), (7,), (8,)]
PASS: all generator linking exponents and positive cyclic-action control
PASS: repeated-root, triple-value, terminal-blowup, strictness, and winding mutations rejected
NON-CLAIM: computation does not certify Nori's theorem or a node-by-node van Kampen derivation
```

The coefficient field is `Q`. The finite specification uses `z=S/T` and
`u=T^5`; all excluded denominators and zero parameters are checked before
localization. The resultant eliminates `z` from `Q[z,u]`. Rational chart
maps are computed in `Q(v)`, where `v=1/T`, without finite-series
truncation. No numerical roots, approximate isolation, source-degree
cutoff, hidden saturation, or new package installation is used.

The original derivative wedge provides an additional oracle for
transversality. The arithmetic genus cross-check is separate from the
no-triple census. An actual cyclic end action is a positive factorization
control, the frozen action is the negative control, and deliberate
mutations test squarefreeness, terminal boundary data, strictness, and
winding. These computations do not replace the imported topological
theorem or an independent review of its application.

The writing-skill heading check passed. Whitespace checks for both new
files returned no diagnostics (exit `1` records new-file differences).
No full repository gate, Lean run, independent mathematical review,
commit, or push was performed. The math-frontier skill kept this packet
on the one extension question and preserved the valid end construction.

## Independent review targets

1. Exhaustiveness of the ratio localization, transverse pairs, and the
   squarefree resultant's exclusion of triple image points.
2. The exact infinity chart maps, all four terminal multiplicity-one
   blowups, and identification of the complete affine pair after blowup.
3. The nodal and transverse hypotheses of Nori on this actual surface,
   together with the strict inequality and simply connected base.
4. Identification of the based end inclusion with linking number and
   the signed exponent `m_0 -> m^4` in the inherited connector.
5. Nontriviality of the frozen word image and the distinction between a
   global finite-complement relation and a single local node relator.
