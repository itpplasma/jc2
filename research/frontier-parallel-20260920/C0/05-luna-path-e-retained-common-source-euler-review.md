# Independent Luna review: C0/C27 Path-E retained-source Euler identity

20 September 2026. **PASS WITH SCOPE.** At current `main`, C27.3--C27.11
are correct under the displayed finite-normalization, generic-direction, and
generic-P-fiber hypotheses. The horizontal-degree/residue adapter, weighted
Euler calculation, Riemann--Roch sequence, and listed controls pass. This is
same-source accounting, not Keller or JC2 closure. No PLAN, proof-graph, or
route-ledger file was edited.

## Frozen inputs

```text
HEAD = origin/main = d98ef466c83b52e9cf5dd1ef390681ccaf93be5e
```
| input | SHA-256 |
|---|---|
| `C0/03-path-e-retained-common-source-euler.md` | `dce68d73e1061e67f9ebfbff21acdde3d7e9fe53b6b171bb9954839c8ebbf4f8` |
| `docs/generic-fiber-mordell-weil.md` | `786f5e3a584595c9b2686b08ba2f2c13b439748aa5cc83369a4f3d1fd3d51ae7` |
| `docs/normalization-boundary-budget.md` | `c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74` |
| `docs/proof.md` | `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534` |
| `path-e-high-genus-20260920/01-logarithmic-lift-obstruction.md` | `4fff8d0d07aa00dc9284e7c02a5a32f0149e0ed49f67491a972ae52221842a89` |
| `path-e-high-genus-20260920/04-luna-review.md` | `03ad9df510138ffafeddb9e87ca38e92607f39d6451b0c6aae0019a65494915e` |
| `frontier-essential-jets-20260920/06-global-euler-missing-sheet-identity.md` | `dc971cae9e4cfee3fc0d15f76686f4e37bd516db897b157d739fae88bb3cf048` |

The source note's own line-8 base is historical; this review uses the current
bytes and base above.

## Replay

Packet 03 has no checker. I ran the following exact local arithmetic/divisor
control (Python 3.14.6, SymPy 1.14.0):

```text
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import sympy as sp
z=sp.symbols('z')
mu,M,eps,g,s,L=sp.symbols('mu M eps g s L')
subs={mu:1+M+eps,L:mu+2*g-2+s}
assert sp.simplify((mu-L).subs(subs)-(2-2*g-s)) == 0
assert sp.simplify((mu-L).subs(subs)-(1+eps-(L-M)).subs(subs)) == 0
assert sp.simplify((L-M).subs(subs)-(2*g+s-1+eps)) == 0
for gv in range(2,7):
  for sv in range(1,5):
    for ev in range(0,4): assert 2*gv+sv-1+ev >= 4+ev
for e in range(1,7):
  assert sp.diff(7+z**e,z)==(1 if e==1 else e*z**(e-1))
for m in range(1,7): assert sp.diff(z**(-m),z)==-m*z**(-m-1)
mu0,M0,eps0,g0,s0,L0=1,0,0,0,1,0
assert L0==mu0+2*g0-2+s0
assert mu0-L0==2-2*g0-s0
assert mu0-L0==1+eps0-(L0-M0)
assert 1*1*3==3 and 0 != 1*1*3
print('REPLAY: PASS (C27 arithmetic/divisor/control suite)')
PY
```

Output: `REPLAY: PASS (C27 arithmetic/divisor/control suite)`.
The contextual `PYTHONDONTWRITEBYTECODE=1 python3 scripts/proof_context.py
--frontier --deps 1` replay also returned the recorded OPEN
`R30_POSITIVE_BRANCH_TRACE_KELLER_GAP` and
`R30_TIME_DEGREE_MISSING_SHEET_BUDGET` independent pass-with-scope statuses.

## Mathematical audit

The finite normalization from `docs/proof.md`, the disjoint boundary budget,
and generic-fiber Lemma 1.3 give

```text
deg_k(E_j)=f_j lambda_(i(j)),
M_i=sum_(j:i(j)=i)e_j f_j,
mu-1=sum_i M_i+epsilon,  epsilon>=0.
```

After a legal generic target-direction choice, every `D_i` is finite over the
`r=P` line. The local DVR pullback of the generic equation of `D_i` gives the
same ramification index `e_j` for `q=Q` on the generic `P`-fiber. Therefore

```text
deg(Z_Q)=sum_j e_j deg_k(E_j)=sum_i lambda_i M_i.       (C27.3)
```

The factor `lambda_i` is essential: it is the horizontal target-curve degree,
not the field degree `mu` and not generally one. Unramified missing labels
remain in this sum.

On the smooth projective generic fiber, `dq` is nonzero on `U_eta` because
`dP wedge dQ` is a unit there. The finite and infinite local expansions give

```text
div(dq)=sum_b(e_b-1)[b]-sum_a(m_a+1)[a],
deg(Z_Q)=mu+2g-2+s.                                     (C27.4--C27.5)
```

The finite map `X_eta -> A1_s` is finite flat of rank `mu`. Integrating its
local fiber-length function gives C27.7: length one on `U_eta`, and generic
boundary length `e_j`. The exceptional `b_j(t)` corrections occur at special
values of the `P` parameter and disappear on the generic `P`-fiber; they remain
in the global C27.1 budget and are not discarded. Thus

```text
chi_c(U_eta)=mu-sum_i lambda_i M_i.                       (C27.7)
```

The projective curve gives C27.8, and the exact sequence

```text
0 -> O_C(E_Q-Z_Q) -> O_C(E_Q) -> O_{Z_Q}(E_Q) -> 0
```

gives C27.9 because the zero-dimensional quotient has length `deg(Z_Q)`,
regardless of whether the distinguished Path-E jet class lies in the
evaluation image. Combining C27.1 and C27.7 gives C27.10, and C27.6 gives

```text
sum_i(lambda_i-1)M_i=2g+s-1+epsilon >= 4+epsilon       (g>=2,s>=1),
```

which is C27.11.

## Redundancy and scope comparison

The reviewed node `R30_GENERIC_FIBER_PICARD_BOUNDARY_IDENTITY` and
`docs/generic-fiber-mordell-weil.md` already contain the relevant ingredients:
Lemma 1.3 gives `deg_k(E_j)=f_j lambda_i`, Proposition 6.1 gives the retained
ramification/Hurwitz identity, and Proposition 7.3 gives the generic
fiber-length Euler formula. The Path-E review already validates the divisor
identity `deg(Z_Q)=mu+2g-2+s`. The global budget is also the previously
recorded `mu-1=sum e_j f_j+epsilon`.

Thus C27.3--C27.5 and C27.7 are derived specializations, and C27.6 is their
same-source recombination with the existing budget. It should not be promoted
as an independent new degree theorem. What is useful and distinct is the
explicit retention of `lambda_i` and `epsilon` in the combined high-genus
inequality; the Picard packet instead controls the rational Picard rank and
does not supply an upper bound for this weighted defect.

## Verdict

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: C27.3--C27.11; horizontal-degree/residue adapter; equality of
  divisorial and generic-fiber ramification indices; weighted Euler integration;
  Riemann--Roch exact sequence; automorphism, unramified-label, vertical,
  localized-etale, and non-Keller controls.
FIRST BAD BRIDGE: none inside C27.3--C27.11 under the frozen finite-normalizer
  and generic-direction hypotheses. The first unsupported bridge toward a
  contradiction is actual polynomial Keller source => a source-uniform upper
  bound incompatible with sum_i(lambda_i-1)M_i >= 4+epsilon.
CONDITIONAL SUFFIX THAT SURVIVES: every actual source satisfying the named
  normalization hypotheses obeys the exact joint identities and high-genus
  weighted lower bound.
NON-CLAIMS: no bound on the weighted horizontal defect; no forcing of
  lambda_i=1 or epsilon=0; no Path-E jet-class vanishing; no mu=1, inverse,
  Keller closure, or JC2 conclusion; no transfer from localized controls.
REOPENING CONDITION: prove the missing same-source weighted upper bound while
  retaining lambda_i, unramified sheets, and epsilon, or derive another source
  restriction contradicting C27.11.
```
