# R29 note 04 independent Luna Max review

18 September 2026. **FAIL WITH SCOPE.** This is the mandatory independent
Luna Max review of notes 03--05, the local-polar family, the two fourfold
checkers, and the packet-13 polar-budget accounting. The reviewer edited no
repository files.

Review inputs were frozen at base commit
`b48df6547f1c488952cdcff4dc2449146d5e95ae` with worktree-patch digest
`c10a67b13c9ba9d3a69b1f0d5c092d62095a71d44f65e183c8bf30bb2f79e235` for the
reviewed local-polar files. The exact file hashes are recorded by the gate
bundle after this note is integrated.

## First invalid bridge

The implication

```text
b != 0 and C0 != b^2/(4e)  ==>  I(F,G)=6
```

is false. In the weight-(1,2) chart `s=v^2 z`, the legal `C0=0` stratum has
an omitted branch at `z=infinity`. The exact checker gives local intersection
7 for

```text
(a,d,e,b,C0,C1,C2,D0)=(0,0,1,1,0,0,0,1), lambda=1
```

and 9 for

```text
(a,d,e,b,C0,C1,C2,D0)=(1,0,1,1,0,0,0,0), lambda=-1.
```

Thus the intermediate equality is refuted. The headline `I<=14` is not
refuted, but its generic `C0=0` branch is unproved.

## Scope that remains valid

- The literal position-honest packet-13 family and legal `b,e` divisions.
- The Hensel uniqueness at `z=-2e/b` on `C0=b^2/(4e)`.
- The exact `A=0`/`A!=0` elimination, including `T=B^2`, on that branch.
- `check_uniform_fourfold_exclusion.py`, which proves only the scoped
  exceptional-branch bound `nu<=8`, hence `I<=14` there.
- The high-contact `[4,2]` elimination when the double zero of `B` is at the
  fourfold root.

The separate `[4,2]` accounting is also incomplete: a quadratic `B` may have
its double zero at the other repeated root, or distribute simple zeros across
the two roots, without satisfying the treated fourfold-root hypothesis.
Therefore complete `[4,2]` and `[4,1,1]` exclusions are not promoted.

## Reopening condition

Supply a complete `C0=0` contact bound with every legal chart and division,
then account for every quadratic-`B` vanishing distribution in `[4,2]`. Freeze
the repaired packet and obtain another independent Luna Max review. Astra Max
is advisory only under `AGENTS.md`; it does not replace this review role.
