# Boundary-data oracle for row-8c admission controls: control (1) complete, controls (2)-(4) not reached

Claim: exact boundary valuation/self-intersection data for the four named
row-8c admission controls, to test the bn1 boundary-MMP classification
line by line.
Evidence status: EXACT-COMPUTATION-SCOPED (control 1 only; controls 2-4 OPEN,
not computed this session).
Base: origin/main `18ce45e3`.
Cell: row 8c, ADMISSION (adjacent to FA/19 RED set item (b1)/(b2)).
Mechanism: two-route exact valuation computation (direct x,y-Jacobian chain
substitution vs. an independent (t,B) chain-rule Jacobian identity) on the
explicit control-(1) charts of row8c-nonmonomial-poleone-max/proof.md s.5,
plus the reviewed coordinate-pole divisibility lemma of
row8c-stub-producer-low/proof.md s.3.
Depends on: row8c-nonmonomial-poleone-max/proof.md (control formulas),
row8c-stub-producer-low/proof.md s.3 (pole-divisibility criterion).
Controls checked against: this task IS itself a control computation for
the bn1-adm boundary-MMP classification (not tested against the punctured
C*xC pair, Danielewski, fold-cusp, Briancon, docs/control-normalization.md,
or RK-map controls; those were out of scope for this checkpoint).
First gap: controls (2)-(4) not computed within the 30-minute budget; the
full dual graph for control (1) back to P^2 (item (a), item (d) full
determinant) needs the predecessor chain in
row8c-nonmonomial-poleone-low/proof.md, not re-derived here — only the
local 2-curve {E,M} sub-chain is computed exactly.

## What was computed for control (1)

Source: `research/autonomous-20260923/row8c-nonmonomial-poleone-max/proof.md`
section 5, m=2, c=1, ell=0: `B=x^3y^2, W=x^2y, G=x(1-B), H=W^3(B-1)^2,
S=G+H, P=S^2-y, Q=S^3+S-(3/2)xy`, carrier `t=xy, x=B/t^2, y=t^3/B`,
`E: B=1+ts`, `M: s=tw`.

Both P and Q are honest polynomials in x,y (S is a polynomial via B,W
being monomials), so every valuation below was computed two independent
ways: **Route 1**, substituting x(t),y(t) along an explicit generic arc
transverse to the divisor (`s=s0` fixed at E, `w=w0` fixed at M) directly
into the x,y-polynomials P,Q,J and reading off `ord_t`; **Route 2**, an
independent chain-rule identity `J(P,Q)_{x,y} = -B(A_t C_B - A_B C_t)`
where `A(t,B)=P`, `C(t,B)=Q` are P,Q re-expressed as functions of (t,B)
(this is NOT the same formula or the same intermediate expression as
Route 1's x,y-Jacobian — it is derived from `dx^dy=-dt^dB/B`, itself
verified by a third, independent symbolic differentiation, see script).
The two routes agree on every entry (script output below), which is the
required disagreement/agreement report: **all entries AGREE**.

```
Route1 (x,y-Jacobian, generic arc)      Route2 (t,B chain-rule)
v_E(P)=-2   v_E(Q)=-3   v_E(J)=-3       v_E(J)=-3   [MATCH]
v_M(P)= 0   v_M(Q)= 0   v_M(J)=-2       v_M(J)=-2   [MATCH]
v_E(x)=-2   v_E(y)=3    v_M(x)=-2  v_M(y)=3
```

`ord_D(dx^dy)`: from the general identity `dx^dy = -dt^dB/B` (verified
directly by symbolic differentiation of `x=B/t^m,y=t^{m+1}/B` for general
m, independent of the control's specific P,Q — script `wedge_check.py`),
`D0` (the t=0 divisor before the two extra blowups) carries `ord=0`
(dt^dB is the standard nonvanishing form there, B=1 is a unit); after the
first free blowup at (t,B)=(0,1), `ord_E(dx^dy)=1` (direct substitution
`B=1+ts0`: `dx^dy=-t\,dt^ds/(1+ts0 t)`, order exactly 1 in t); after the
second free blowup `s=tw`, `ord_M(dx^dy)=2` (`dx^dy=-t^2\,dt^dw/(1+t^2w)`,
order exactly 2). Cross-check by the standard recursive blow-up formula
(order of predecessor curve through the center, +1): `E: 0+1=1`,
`M: 1+1=2` — **MATCHES** the direct computation, and matches the value
`ord_M(dx^dy)=2` stated in the task prompt.

## (a)/(d) Dual graph and intersection form — LOCAL part only

Both blowups are "free" (ordinary point blowups on a single existing
divisor, not at a marked node — no second boundary component is forced
through the centers by the given chart data). Standard blowup arithmetic
gives the local chain

```
... D0(n0-1) -- E(-2) -- M(-1)
```

where `n0` is D0's self-intersection *before* these two blowups (E is
born at -1, drops to -2 when M is blown up on it; M is born at -1; D0
drops by 1 for the first blowup only). `n0` and the rest of the graph
back to P^2 depend on the predecessor toric/weighted-blowup chain in
`row8c-nonmonomial-poleone-low/proof.md`, not re-derived this session
(**first gap** for item (a)).

The local 2x2 intersection matrix on `{E,M}` (E.M=1, the only new
incidence) is

```
[ -2   1 ]
[  1  -1 ]     det = (-2)(-1) - 1 = 1   (unimodular)
```

Trace = -3 < 0, det = 1 > 0: both eigenvalues negative, so this local
block is **negative definite**, signature (0,2). This is consistent with
(but does not by itself establish) unimodularity of the *full* boundary
form, which needs `n0` and the rest of the chain.

## (c) Regularity, dominance, ramification on M

`v_M(P)=v_M(Q)=0`: **F is regular at M.** Along the generic arc
`s=tw, w=w0` fixed, `(P,Q)|_{t=0} = (w0^2, -w0^3-w0)`, matching the
paper's `(P,Q)|_M=(w^2,-w^3-w)` exactly (script `control1_oracle.py`
prints these as the t^0 coefficients). Eliminating w: `Q^2 = P(P+1)^2`
(a nodal cubic, node at `P=-1`). The parametrization `w -> (w^2,-w^3-w)`
is generically injective (`Q(-w)=-Q(w)`, and P(w)=P(-w) forces w=-w
unless Q=0`), so F|_M is dominant onto this curve with **generic
ramification index e_M=1** (it is the normalization map of the nodal
cubic; the only excess ramification is at the two points over the node,
an isolated locus, not the generic behaviour the task's e_M asks for).

`v_M(J)=-2 != 0`: J(P,Q) (as a polynomial in x,y) has a genuine pole
along M, because `v_M(x)=-2` even though P,Q themselves are regular
there — this is not a contradiction (regular functions can have a
singular/polar differential when the ambient chart coordinate itself is
polar). Both routes agree exactly on this value.

## (e) Global E/M-pole-one coordinate: NO, by the reviewed criterion, cross-checked

Apply the coordinate-pole divisibility lemma, `row8c-stub-producer-low
/proof.md` s.3: for any valuation v with v(x)=-m<0, every polynomial
coordinate H is either bounded (`H=lambda y+mu`, so v(H)>=0) or has pole
order a **positive multiple of m**. Here the independently-verified
hypothesis is `m=2` at both E and M (`v_E(x)=v_M(x)=-2`, confirmed by
both routes above). `-1` is neither `0` nor a positive multiple of `2`,
so **no global polynomial coordinate f can have `v_E(f)=-1` or
`v_M(f)=-1` on this control** — matching the source proof's own
conclusion in its section 5 ("forbids a global polynomial coordinate of
pole one at either valuation"). This is EXACT-COMPUTATION-SCOPED evidence
(the lemma is a cited, separately reviewed input; this task's own
contribution is the independent re-verification of `v_E(x)=v_M(x)=-2`
and of `v_E(J)`, `v_M(J)` feeding it).

## What distinguishes control (1) from a genuine Keller admission datum

`v_M(J)=-2 != 0` (target: `J` should restrict to a nonzero **constant**
on an admitted M-chart under the bn1 classification's Keller marking) —
J has a pole, not a nonzero constant value, on M in this control. That
single line (`v_M(J)=-2`) is the discriminating test: any boundary-MMP
classification input that assumes `J|_M` = nonzero constant fails on this
control at exactly that line.

## Not reached this session

Controls (2) stub-producer, (3) bb2 Morrow-Ramanujam (12-curve tree), and
(4) the short-stub automorphism baseline were not computed — the 30-minute
budget was consumed by control (1)'s full two-route oracle and the (a)/(d)
partial dual-graph derivation. README.md records this as an open
checkpoint for a follow-up task; the scripts here (`control1_oracle.py`,
`wedge_check.py`) are reusable templates (same two-route pattern) for
controls (2)-(4).
