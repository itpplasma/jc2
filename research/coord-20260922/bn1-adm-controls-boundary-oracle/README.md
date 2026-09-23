# bn1: exact boundary-data oracle for row-8c admission controls

Status: EXACT-COMPUTATION-SCOPED (control 1 only). Evidence only, not a
proof; no rho search. Purpose: give the bn1-adm-boundary-mmp-classification
task line-by-line data to test its classification against, per hostile
control. See `proof.md` for the 15-line card and derivations.

## Control (1) — row8c-nonmonomial-poleone-max s.5 (COMPLETE this checkpoint)

m=2, c=1, ell=0. `B=x^3y^2, W=x^2y, S=x(1-B)+W^3(B-1)^2, P=S^2-y,
Q=S^3+S-(3/2)xy`. Carrier `t=xy, x=B/t^2, y=t^3/B`; `E: B=1+ts`,
`M: s=tw`. Two independent oracle routes agree on every entry (see
`control1_oracle.py`, `wedge_check.py`).

| divisor | self-int (local) | ord(dx^dy) | v(P) | v(Q) | v(J) | notes |
|---|---|---|---|---|---|---|
| D0 (t=0, pre-blowup) | n0 (not recomputed, see gap) | 0 | n/a | n/a | n/a | predecessor divisor |
| E (B=1+ts) | -2 (born -1, drops 1 when M is blown up) | 1 | -2 | -3 | -3 | v(x)=-2, v(y)=3 |
| M (s=tw) | -1 | 2 | 0 | 0 | -2 | F regular & dominant on M, e_M=1 (generic); v(x)=-2, v(y)=3 |

Local `{E,M}` intersection matrix `[[-2,1],[1,-1]]`: det=1 (unimodular),
negative definite (trace -3<0, det 1>0). Full graph back to P^2 (D0's
self-intersection `n0` and everything before it) is NOT recomputed here —
it lives in `row8c-nonmonomial-poleone-low/proof.md`, out of this
session's budget.

**Line that distinguishes control (1) from a genuine Keller-marked
admission datum:** `v_M(J)=-2` (a pole), where the bn1 classification's
Keller marking needs `J|_M` = a nonzero **constant**. Any classification
step that assumes constant J on M fails at exactly this line.
Independently, `v_E(x)=v_M(x)=-2` feeds the reviewed coordinate-pole
divisibility lemma (`row8c-stub-producer-low/proof.md` s.3) and rules out
any global polynomial coordinate `f` with `v_E(f)=-1` or `v_M(f)=-1` on
this control (pole order must be a positive multiple of 2, or the
coordinate is bounded) — so item (e) is **NO** here, matching the source
proof's own conclusion.

## Controls (2)-(4): NOT REACHED this session

The 30-minute time budget was spent on control (1)'s full two-route
oracle (items a-e) plus the wedge-identity cross-check. Controls (2)
stub-producer (`row8c-stub-producer-low/proof.md`), (3) bb2
Morrow-Ramanujam 12-curve tree (`bb2-r8c-A-morrow-ramanujam/proof.md`),
and (4) the short-stub tame-automorphism baseline
(`row8c-actual-chart-admission-low/short-stub-coordinate.md`) are open
follow-up checkpoints. `control1_oracle.py`'s two-route pattern (direct
x,y-polynomial substitution along a generic transverse arc, vs. an
independent (t,B) chain-rule Jacobian identity) is a reusable template
for them, since (2) and (4) are given as explicit polynomial/automorphism
data in their own source files; (3) additionally needs its 12-curve dual
graph read out of the bb2 proof before any valuation computation.

## Scripts

- `wedge_check.py` — symbolic proof that `dx^dy=-dt^dB/B` for the general
  first-free carrier `x=B/t^m, y=t^(m+1)/B`, any m (Route-2 input for
  `ord(dx^dy)` at D0/E/M). PASSES.
- `control1_oracle.py` — control (1) full oracle: builds P,Q,J as honest
  x,y-polynomials, evaluates both at E/M via a generic transverse arc
  (Route 1) and via an independent (t,B) chain-rule Jacobian formula
  (Route 2), reports `ord_t` for P,Q,J,x,y at each divisor. Both routes
  agree on every entry (script output archived in this file's table
  above; rerun with `timeout 120 python3 control1_oracle.py`).

## Non-claims

This is evidence for testing the bn1 classification, not an exclusion or
admission theorem in itself. No self-intersection is claimed for the
full P^2-to-M/E chain beyond the local `{E,M}` block. No claim is made
about controls (2)-(4).
