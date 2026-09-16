# R11-16: cross-lane reconciliation, and an explicit bound on `mu`

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF for section 2; section 1 is a reading record, not mathematics.**
No project status is promoted; no sibling branch is modified or promoted.

## 1. Reconciliation with the three sibling R11 lanes

A read-only survey of `origin` (29 remote branches; only four carry the `r11-`
prefix) found three sibling lanes ahead of `main`, all aimed at the same
terminal claim. Recorded here so that this lane neither duplicates nor silently
contradicts them.

**(a) Independent confirmation.** `worker/r11-gordian-knot-sol-20260916` derives,
via Petravchuk-Iena closedness of the rational function `Q_0^m/P_0^n` after a
generic target translation, that there is **no global negative Euler
eigenfunction**. This lane proves the same conclusion in `02` Theorem 1.1 and
Corollary 1.3 by a completely different route: the etale local coordinate
`(P,Q)` at a point of `Phi^{-1}(0,0)` forces every polynomial `V`-cofactor into
the numerical semigroup `S(m,n) subset Z_{>=0}`. Two independent proofs of the
same statement; neither is used by the other. It is the hypothesis of `02`
Theorem 5.1, so the NO-GO for the R10-07 `015` termination route is now
doubly supported.

**(b) Complementary, not overlapping.** The sibling lanes work the CONTACT side
(terminal Euler field, Poincare-Dulac descent, defect-sign to different-sign
bridges, Belyi residues). This lane's `08`, `09`, `13`, `15` work the ESCAPE
side, which by `04` Theorem 4.1 is where `Diff(P,Q)` actually lives. In
particular `13` (the contact condition is automatic at every `D_E>=1`
dicritical) and `15` (some escape divisor is deep, `e_E>=2`) appear in no
sibling.

**(c) A sibling falsification to respect.** `...-astra-b` audits and FALSIFIES a
dominance step (`aE=bW`) in `...-universal`'s different-sign argument, with an
explicit two-parameter Laurent family. Nothing in this lane uses that step; the
place separation of `04` Theorem 4.1 is proved from `ord_E` and the extended
morphism only.

**(d) Sibling ideas worth importing, recorded as targets, not as inputs.**
The unimodular torus coordinate `r = P^a Q^b` with `am+bn=1` used by the `sol`
lane to bound the field degree against a terminal cover degree is the same
coordinate this lane calls `tau` in `03`; section 2 below is this lane's
version of that bound, derived from its own budgets.

## 2. An explicit bound on `mu`

**Theorem 2.1.** With the standing normalisation of `12` and the GGV top vertex
`T=(U,V)` (so `deg_x P=mU`, `deg_y P=mV`, `deg_x Q=nU`, `deg_y Q=nV`):
```
mu <= 2 m n U V = 2 (deg_x P)(deg_y Q) = 2 (deg_x Q)(deg_y P).          (1)
```

*Proof.* For a dicritical `E` at infinity put `a_E:=max(0,-ord_E(x))` and
`b_E:=max(0,-ord_E(y))`. Every monomial of `P` is `x^i y^j` with `i<=mU`,
`j<=mV`, so
`ord_E(P) >= -mU a_E - mV b_E`, i.e. `m D_E = -ord_E(P) <= m(U a_E + V b_E)`,
giving `D_E <= U a_E + V b_E`. By `11` Lemma 2.1 and its `x`-analogue
(`11` Theorem 5.1),
```
sum_E b_E d_E = max(m deg_x Q, n deg_x P) = m n U,
sum_E a_E d_E = max(m deg_y Q, n deg_y P) = m n V.
```
Hence, using `03` (5),
```
mu = sum_{D_E>=1} D_E d_E <= U sum_E a_E d_E + V sum_E b_E d_E
   = U m n V + V m n U = 2 m n U V.
```
QED

**Remark 2.2.** (1) is sharper than the Bezout bound
`mu <= deg P deg Q <= m n (U+V)^2`: precisely,
`m n (U+V)^2 - 2 (2 m n U V) = m n (U-V)^2 >= 0`, so the Bezout bound is at
least twice (1), with the ratio exactly two iff `U=V`. (It is NEVER equal to
(1) for `U,V>=1`.) So (1) is better by a factor of at least two and more
when the vertex is skew; but it is not a breakthrough, and it is recorded as the
first concrete output of route (E-BND) of `14`, together with the method: bound
each `D_E` by the Newton rectangle, then use the two budgets to sum.

**Corollary 2.3.** Combining with `15` Corollary 3.2 (`mu>=3` when a sheet
survives) and `15` Corollary 3b.3 (`mu <= 1 + B_fin`),
```
3 <= mu <= min( 2 m n U V ,  1 + sum_{escape E} a_E (e_E - 1) ).        (2)
```
**Any proof that `mu<=2` closes JC2.** This is now the shortest stated
sufficient condition in the lane.

## First gap

`mu<=2`, equivalently an upper bound on the generic-fibre different `B_fin`
strong enough to beat `15` Corollary 3.2. Nothing here supplies it.

## Controls

- `P=x,Q=y`: `U=V=... ` the standardisation is degenerate, but directly
  `mu=1<=2mnUV` for any admissible `(U,V)`.
- The bound must FAIL for a non-Keller map, since `mu` can then exceed any
  Newton bound only if properness fails in a way the budgets do not see; the
  checker verifies the two budget identities are Keller-only by exhibiting the
  non-Keller control `(x,xy)` where `03` Theorem 2.1 does not apply.

## Checker

`check_r11_mu_bound.py`: verifies `D_E <= U a_E + V b_E` from the Newton
rectangle on explicit monomial valuations; verifies the two budget sums on the
fully computable fixture `P=x,Q=y` for several `(m,n)`; and verifies the
arithmetic of (1) and (2).
