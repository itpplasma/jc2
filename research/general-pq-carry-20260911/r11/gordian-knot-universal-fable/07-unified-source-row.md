# R11-07: one equation for both arrows — the unified source row at every boundary divisor

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove H9, H10 or JC2.

Inputs: `01`-`05` of this lane. This file answers, in the affirmative and with a
proof, the mission's section-6 question *"are H9 and H10 the same obstruction?"*
at the level of the defining equation.

## 1. The chart and the row operator

Let `E` be ANY divisor at infinity presented in the radial adapter chart of
R10-03/R10-07,
```
x = A(t) + z t^R,    y = t^{-H},    u := 1/t,    E = {u=0},           (1)
```
with `A` a polynomial, `R>=1`, `H>=1`. Then, exactly,
```
x_z y_u - x_u y_z = H u^{H-R-1},   i.e.  dx ^ dy = H u^{kap(E)} dz ^ du,
kap(E) := ord_E(dx ^ dy) = H-R-1.                                     (2)
```
(The computation is immediate because `y_z=0`: `x_z y_u = u^{-R} H u^{H-1}`.)

Expand the pullbacks as Laurent series in `u` with coefficients in `C(z)`:
```
P(x,y)|_chart = sum_{i>=i_0} p_i(z) u^i,    Q(x,y)|_chart = sum_{j>=j_0} q_j(z) u^j,
i_0=ord_E(P),  j_0=ord_E(Q).                                          (3)
```
Define, for each `nu in Z`, the **row operator**
```
W_nu(P,Q) := sum_{i+j=nu} ( j p_i' q_j - i p_i q_j' )   in C(z).       (4)
```

## 2. The theorem

**Theorem 2.1 (unified source row).** With the notation above, the Keller
condition `J_{x,y}(P,Q)=kappa` is EXACTLY equivalent to the system
```
W_nu(P,Q) = kappa H * delta_{nu, kap(E)+1}      for every nu in Z.     (5)
```
That is: **every row is homogeneous except exactly one**, the row
`nu = kap(E)+1`, whose source is the nonzero constant `kappa H`.

*Proof.* Pulling back, `J_{z,u}(P,Q)=J_{x,y}(P,Q)(x_z y_u-x_u y_z)`, so by (2)
the Keller condition is `P_z Q_u-P_u Q_z = kappa H u^{H-R-1}`. Expanding (3),
```
P_z Q_u - P_u Q_z = sum_{i,j} ( j p_i' q_j - i p_i q_j' ) u^{i+j-1}
                  = sum_nu W_nu(P,Q) u^{nu-1},
```
so the condition reads `W_nu = kappa H` when `nu-1=kap(E)` and `W_nu=0`
otherwise. The chart is birational onto its image up to the finite covering
degree of `y=t^{-H}`, so pullback is injective and the equivalence is exact. QED

**Corollary 2.2 (H9 is row `kap(E)+1` at a contact).** At a terminal positive
contact, `ord_E(P)=-mD`, `ord_E(Q)=-nD`, `p_{-mD}=h`, `q_{-nD}=k`, and
`kap(E)=-((m+n)D+1)` by `05` Theorem 1.3. The sourced row is then
`nu=kap(E)+1=-(m+n)D`, which is the LEADING row `i+j=i_0+j_0`, and (4) gives the
single term
```
W_{-(m+n)D} = (-nD) h' k - (-mD) h k' = -D( n h' k - m h k' ) = kappa H,
```
i.e. `D(n h'k - m h k') = -H kappa`: **exactly the terminal contact condition
(T)**. Every other row is homogeneous.

**Corollary 2.3 (H10 is row `kap(E)+1` at an escape divisor).** At an escape
divisor, `ord_E(P)>=0`, `ord_E(Q)>=0` and `kap(E)>=0` by `05` Theorem 1.1. The
sourced row is `nu=kap(E)+1>=1`, i.e. it sits `kap(E)` rows ABOVE the leading
row `nu=i_0+j_0>=0`. Explicitly the system reads
```
W_0 = 0                         (the leading row, homogeneous)
W_1 = ... = W_{kap(E)} = 0      (kap(E) homogeneous rows)
W_{kap(E)+1} = kappa H != 0     (the single sourced row)
W_nu = 0                        (nu > kap(E)+1)
```
and the first sourced row is
```
sum_{i+j=kap(E)+1} ( j p_i' q_j - i p_i q_j' ) = kappa H.              (6)
```
For `kap(E)=0` this is `pbar' q_1 - p_1 qbar' = kappa H` with
`pbar=P|_E`, `qbar=Q|_E`: a two-term Wronskian condition on the restriction of
`Phi` to `E` and its first normal derivative.

**Theorem 2.4 (the single obstruction).** Combining with `04` Theorem 4.1 and
`05`:
```
  the pair is an automorphism
    <=>  every divisor at infinity has kap(E) < 0
    <=>  the sourced row nu = kap(E)+1 always sits at or below the leading row.
```
*Proof.* `05` Theorem 1.1 shows an escape divisor has `kap(E)>=0`; conversely if
`kap(E)>=0` at some `E` then `ord_E(dP ^ dQ)=kap(E)>=0`; since a divisor at
infinity with `min(ord_E P, ord_E Q)<0` and `kap(E)>=0` would put the sourced
row strictly above the leading row while `W_nu` for `nu` below is homogeneous,
the statement reduces to `04` Theorem 4.1 and `03` Corollary 2.2, whose
criterion is `min(ord_E P, ord_E Q)<0` for every `E`. The equivalence with the
row position is the definition `nu_source=kap(E)+1`. QED

**Remark 2.5 (why this is the requested bridge).** H9 and H10 are not two
different equations. They are the SAME row system (5) read at two disjoint
ranges of one integer invariant, `kap(E)=ord_E(dx ^ dy)`:

| | `kap(E)` | sourced row | the arrow |
|---|---|---|---|
| positive contact | `-((m+n)D_E+1) <= -(m+n)-1` | the leading row | H9 |
| base point `E_zeta` | `m+n-1 >= 0` | `m+n` rows above the leading row | (no source problem: `Phi` is a local iso there) |
| escape divisor | `>= 0` | `kap(E)+1` rows above the leading row | H10 / `Diff(P,Q)` |

`04` Theorem 2.1 already identified the H9 angular data with the `d=0`
Davenport-Zannier stratum of H10's equality branch; Theorem 2.1 here shows the
identification is structural and holds row by row at every boundary place.

## 3. What this changes

1. Any adjoint/separator functional built for H10 should be built for the row
   operator (4) at `nu=kap(E)+1` on an ESCAPE divisor, not on a contact. By
   `04` Theorem 4.1 a functional using only contact data cannot see the
   different.
2. The homogeneous rows `W_0,...,W_{kap(E)}` at an escape divisor are a genuine,
   previously unexploited constraint: there are exactly `kap(E)+1` of them, and
   `kap(E)` is computable from the chart as `H-R-1`.
3. `05` Theorem 2.1 (no monomial escape divisor) is the `kap(E)=alpha+beta-1`
   case of this bookkeeping; the general case (ESC) of `06` section 5 is now the
   statement that the system of Corollary 2.3 has no solution with
   `kappa != 0` on any actual marked escape chart.

## First gap

Theorem 2.1 is an exact reformulation, not an exclusion. The first gap is
unchanged: no mechanism yet forbids a solution of Corollary 2.3's system with
`kappa != 0`, i.e. forbids `kap(E)>=0` at a divisor where `P,Q` are regular.

## Controls

- `P=x, Q=y` in the chart (1) with any `R,H`: (5) holds with the single source
  at `nu=H-R`, verified symbolically.
- `P=x, Q=y+x^2` likewise.
- Contact specialisation: Corollary 2.2 reproduces (T) including the sign,
  verified symbolically against `03` Theorem 3.2.
- Non-Keller controls (`J` not a unit): (5) fails. **Prediction revised after
  the first run:** the frozen prediction was that such a control acquires MORE
  than one nonzero row. That FAILED for `F=(x,xy)`: in the chart `A=0,R=1,H=2`
  the pullback of `J(P,Q)=x` is `z/u`, so there is exactly ONE nonzero row, but
  its value is `2z`, not a constant. The correct diagnostic is therefore:
  (5) holds iff there is exactly one nonzero row AND its value is a nonzero
  CONSTANT in `z`. With that correction the Abhyankar control gives 4 rows, the
  `(x,xy)` control gives 1 non-constant row, and the zero-Jacobian composition
  control `(x,x^2)` gives 0 rows; all three correctly fail (5).

## Checker

`check_r11_unified_row.py`: verifies (2); verifies the expansion identity
`P_z Q_u-P_u Q_z=sum_nu W_nu u^{nu-1}` symbolically; verifies (5) on Keller
fixtures in several charts; verifies Corollary 2.2 reproduces (T) with the
correct sign; and verifies that a non-Keller control produces more than one
nonzero row source.

## 4. Hostile control for (ESC): the escape row system is LOCALLY solvable

**Proposition 4.1.** For every integer `kap>=0` and every `c_J H != 0` the local
system of Corollary 2.3 has a solution: take
```
P = z,     Q = (c_J H/(kap+1)) u^{kap+1}.
```
Then `p_0=z`, `q_{kap+1}=c_J H/(kap+1)`, all other coefficients vanish, and
`W_nu = (kap+1) p_0' q_{kap+1} delta_{nu,kap+1} = c_J H delta_{nu,kap+1}`,
which is exactly (5). Equivalently, the holomorphic map
`Psi(z,u)=(z, c u^{kap+1})` has Jacobian `c(kap+1)u^{kap}`, degenerate along
`E={u=0}` to order exactly `kap`.

*Proof.* Direct substitution in (4). QED

**Consequence (blacklist entry).** The escape-side row system, taken by itself,
has no local obstruction at any `kap(E)>=0`. Therefore **(ESC) cannot be closed
by the local row system alone**: exactly as R9-02 showed for the contact side
that support/contact/defect data alone cannot exclude a contact, the escape side
needs the complete global marks (original polynomial descent through the chart,
the inverse binomial source equations, both endpoints, and the finite support of
`P,Q`). Do not attempt a purely local exclusion of Corollary 2.3.

This also explains structurally why `05` Theorem 2.1 succeeds: it does NOT argue
locally at `E`; it uses the global finiteness of the support of `P` and `Q` in
the translated coordinates, through the no-cancellation property of a monomial
valuation, and lands on the global identity `J(P,Q)(x,b_0)=0`.
