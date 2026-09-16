# Global Lie/key checker replay

2026-09-16. Evidence class: **COMPUTATIONAL REGRESSION ONLY**. The universal identities are justified by the algebraic derivation in `01-global-lie-algebra.md`; this finite replay is not their proof.

Decision: **FOLLOW THROUGH**.

The predictions frozen in `01-global-lie-algebra.md` were executed exactly with SymPy using the committed checker `check_global_lie_key.py`.

Result:

```text
PASS: global Lie/key identities and 16 top-x coefficient controls
```

The four independent polynomial Keller fixtures were:

1. `P=x+y^2`, `Q=y`, `kappa=1`;
2. `P=x`, `Q=y+x^3`, `kappa=1`;
3. `P=x+y^2`, `Q=y+(x+y^2)^3`, `kappa=1`;
4. `P=2x+y^2`, `Q=3y+(2x+y^2)^2`, `kappa=6`.

For each fixture the checker verified:

- `partial_P(P)=1`, `partial_P(Q)=0`, `partial_Q(P)=0`, `partial_Q(Q)=1`;
- `[partial_P,partial_Q]=0` on both source coordinates;
- `[V,partial_P]=-m partial_P`, `[V,partial_Q]=-n partial_Q` on both source coordinates;
- `V(P)=mP`, `V(Q)=nQ`;
- `V=B d/dx-A d/dy` and `div V=m+n`;
- after defining the terminal-algebra control `K=A/c-y`, `V(y)=-c(y+K)` and `(V+c)y=-cK`;
- the explicit formulas for `partial_P K`, `partial_Q K`, and `V(K)`;
- reconstruction of the polynomial potential `Phi` and the normal form
  `V=((m+n)x+c Phi_y)d/dx-c Phi_x d/dy`.

Separately, for every `1<=d<=4`, `1<=p<=4`, with independent symbolic coefficient polynomials `k_d(y)` and `f_p(y)` and deliberately nonzero lower `x` terms, the checker verified that the coefficient of `x^(p+d)` in the Hamiltonian normal form is exactly

```text
c*(p/(d+1)*k_d'(y)*f_p(y) - k_d(y)*f_p'(y)).
```

Thus the finite checker found no sign or omitted-lower-row error in the derivation of equation (24).

No H9/H10 theorem is promoted by this replay. The next executable mathematical target is to compare the exact divisibility relation

`R_x^(d+1)=gamma*k_d^U`

and radial multiplicity bound

`ord_0(k_d)>d*R_t/H+1`

with the literal H6 primitive/successor/root arithmetic, seeking either a contradiction or a strictly smaller legal state.
