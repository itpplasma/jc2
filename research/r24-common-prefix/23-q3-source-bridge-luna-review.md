# R27 note 22 — independent Luna Max review

19 September 2026. **PASS WITH SCOPE: the first source-to-chart bridge is
correctly left OPEN; no repair to note 22 is required.** This review checks
the stated first gap, the exact controls, and the unstaged sixfold-checker
repair. It does not promote any graph node or edit `PLAN.md`/
`docs/proof-graph.yaml`.

## Frozen review packet

The base is

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

At review load the only in-scope worktree changes were the two candidate
notes and the unstaged checker repair. Their SHA-256 values are

```text
82aa7c68e06fdd54fdc6ffefc8a329296a844b3f716e845fa06e51996ff7ebd3  22-q3-rns-source-bridge-audit.md
b5a6effc3c0a301c62dfd7549413044412de5473670849a5d11308736da7a9d0  48-q3-two-two-one-one-completeness-synthesis.md
004da89812cb5640e712a6b9356a344bac9a36a64e1a50c29dd9da5347de3e82  check_q3_sixfold_all_positions.py
```

The binary `HEAD` diff of the checker repair has digest
`383d5209912831f62dc0e888c153da03aa58958b7e242f99ab0ab15a1d130a76`.
The manifest consisting of the base and these four frozen input records has
digest `fb1610c970826f9de145c0083c3602b2343acd033758939169978d445240d7e8`.

## Audit of the first gap

The candidate identifies the correct first unsupported implication:

```text
every literal q=3, ell=0, r=2 passport source
  -> maximal-span face + normalized corner + direct nonzero m=1 row
     + removable constant common prefix.
```

Notes 01–03 explicitly assume a maximal-span squarefree face and then carry a
general prefix `Z=h(T)+T^Delta W`. Note 03's corrected leakage theorem only
restricts the first leakage row (`2m-1 <= Delta-2`) and treats the even-Delta
resonance; it does not prove `m=1`, a nonzero direct scalar, or `h` constant.
Notes 20–21 independently state exactly this boundary. Thus note 22 is
correct not to claim that the RNS passport reduction proves the packet-13
hypotheses. Its statement that `Z=alpha+T^4 W` is a legal terminal chart is
conditional on the displayed face, direct-row, and constant-prefix data; it
is not presented as a universal bridge.

The diagonal scaling repair is also scoped correctly. Once
`C(Z)^2=gamma^2 Z^(-4)(Z-alpha)^2`, `gamma*alpha != 0`, the normalized corner,
and the direct nonzero scalar are supplied, it preserves the Jacobian,
support, and nonvanishing leakage while sending the finite root to one and
the zeroth row to `A(W)=W^2`. A nonconstant `h(T)-alpha` remains nonconstant
under this scaling; removing it would generally be a rational, not a legal
polynomial, source operation.

The `Pctrl` example is an exact native support/prefix control, not a Keller
pair. Its use is only to show that rectangle support and approximate-root
data do not remove the prefix. The candidate explicitly retains that scope
and makes no counterexample or JC2 claim.

## Exact replay

The named controls replayed with exit code zero:

```text
python3 research/r24-common-prefix/check_global_prefix.py
  PASS: 660/660 exact checks
python3 research/r24-common-prefix/check_terminal_newton.py
  PASS: 78/78 exact checks
python3 research/r24-common-prefix/check_terminal_self_interaction.py
  8/8 PASS
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
  PASS R27 smallest-q3 polar budget; infinity orders 27,30; affine length 24
```

These are finite controls only and support the candidate's stated surviving
conditional suffix; they do not supply the missing source bridge.

## Sixfold checker repair

The old frozen checker was replayed directly with

```text
git show HEAD:research/r24-common-prefix/check_q3_sixfold_all_positions.py | python3 -
```

and failed at the old `gamma[2]` assertion (exit 1, `AssertionError`, line
117). The unstaged repair then passed:

```text
python3 research/r24-common-prefix/check_q3_sixfold_all_positions.py
  PASS q=3 sixfold exclusion at every opposite-root position
```

The sign change is mathematically real: the exact series calculation gives
`gamma[2]=P2/4`, so the repaired assertion is `gamma[2]-P2/4==0`; the old
plus sign was false. The remainder change is also safe: after `alpha=0`,
`r15=0` supplies `4*C2^3+27*d0^2=0`. Polynomial remainder reduction modulo
that relation gives `r18 = 7776*C2*d0^4` on the relation. Direct substitution
does not rewrite the `C2^6` term in SymPy's expression tree, so the old
single `subs` check was a checker defect, not a mathematical change.

The repair changes only these two exact identities; it does not alter the
local branch construction, legal divisors, Groebner unit check, or theorem
scope. **Repair verdict: safe, scoped checker repair; no promotion.**

## Final verdict

Note 22 accurately locates the first gap and preserves all relevant
nonclaims. The normalized polar-budget controls are replayable under their
stated hypotheses, while the passport-to-face/prefix/direct-row bridge
remains OPEN. The sixfold checker repair fixes a genuine base assertion
failure without changing the `[6]` exclusion's scope.
