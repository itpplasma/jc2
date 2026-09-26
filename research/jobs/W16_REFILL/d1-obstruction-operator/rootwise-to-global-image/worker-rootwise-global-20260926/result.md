# Exact membership obstruction in the degree-3 residual array

26 September 2026. Consumer `W16_INTEGRALITY`. Scoped exact no-go for the
residual branch `d=1, p=2, q=3, deg(r)=3`, with the unchanged common arrays,
`r` a nonzero cubic, `A0=alpha*r^2`, `B0=beta*r^3`, and
`alpha,beta != 0`. This uses the strict-system rows over `C` in the marked
source coordinate. No coordinate change, prime relabeling, or source/cover
transfer is made. The required `kappa != 0` is retained; the contradiction
below in fact does not need its value.

## Proof

The exact rows in `full-array-cut.md` include the R1 identity

```text
2*A0*B1 = 3*B0*A1
```

and literal membership conditions

```text
u^3*A1(1/u) - 2*u^5*A0(1/u) in C[u],                 (H^P_1)
u^4*B1(1/u) - 3*u^8*B0(1/u) in C[u].                 (H^Q_2)
```

Since `deg(A0)=6` with nonzero leading coefficient, the second term of
`H^P_1` has a nonzero `u^-1` coefficient. For the difference to be a
polynomial, `u^3*A1(1/u)` must cancel that coefficient. Terms of degree above
4 in `A1` would give uncancelled powers below `u^-1`; degree below 4 cannot
cancel it. Hence `deg(A1)=4` (with its leading coefficient fixed by this
cancellation).

R1 and the nonzero polynomial `r` give, by cancellation in the domain
`C[s]`,

```text
B1 = (3*beta/(2*alpha))*r*A1.
```

Thus `deg(B1)=3+4=7`, with nonzero leading coefficient. In `H^Q_2`,
`u^4*B1(1/u)` then has a nonzero `u^-3` term. The other term
`3*u^8*B0(1/u)` has lowest exponent `8-deg(B0)=8-9=-1`, so it cannot cancel
that `u^-3` term. Therefore `H^Q_2` is not in `C[u]`, a contradiction.

This proves emptiness of the requested same-array residual system already
from `R1`, `H^P_1`, and `H^Q_2`. Consequently no choices of `X,Y,B3`, the
scalar endpoint parameter, `R0,R2--R6`, `K1,K2`, or the remaining membership
rows can complete it. No division by a possibly zero array coefficient is
used: only the nonzero constants and nonzero polynomial `r` are cancelled.

## Scope and falsifier

The exact W16 edge advanced is the formerly open full finite-array test for
this one `d=1,p=2,q=3,deg(r)=3` branch: it is excluded, so the endpoint cut
and its shared `B3` need not be further eliminated in this branch. The hostile
falsifier is a completion with `deg(A1)=4` satisfying R1 and `H^Q_2`; the
leading `u^-3` term above rules that out independently of every free array
coefficient. No computation was needed: the falsifier is a common polynomial array whose
`H^Q_2` row is polynomial despite its forced nonzero `u^-3` coefficient; the
R1 identity and cubic degree contradict that directly.

Remaining same-source gap: all other profiles, including other `d,p,q` or
`deg(r)` strata, remain open to this capsule. No universal W16 chart admission,
actual-prime coverage beyond the fixed source scope, q>1 transfer, literal
integrality producer, or W16/JC2 conclusion follows.
