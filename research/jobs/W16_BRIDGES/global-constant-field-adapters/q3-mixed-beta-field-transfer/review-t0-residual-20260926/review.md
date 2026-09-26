# Independent residual audit: q=3, t=0

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Scope: only the residual
`t=0` strata of the corrected q=3 mixed-beta chart. Result: **SCOPED NARROWING**.
The existing corrected `t!=0` exclusion and its independent PASS WITH SCOPE
are accepted as prior evidence; this review does not re-expand that case.

The residual actual chart maps are

```text
x=u^(-3),  y=u^4*c-a*u^2-b*u,  K_source=C(x,y) subset K_cover=C(u,c),
[K_cover:K_source]=3.
```
There are three coefficient profiles after lawful diagonal scaling: `w^3`
(`t=0,b!=0,a=0`), `w^2+w^3` (`t=0,b!=0,a!=0`), and `w^2`
(`t=b=0,a!=0`). The mixed profile keeps both coefficients nonzero; scaling
transports the same `P,Q` and their Jacobian, but is not a target-ring
stabilizer. All conclusions remain conditional on these being actual admitted
charts with the stated source map.

The exact intersections recorded by the pivot are consistent with the source
map and do not by themselves force the Jacobian to vanish. For `b!=0`, with
`H=xy^3+b^3-3ab*y` and `B=xH`, the whole-chart intersection is
`C[y,H,B]` with relation `y^3 B=H(H-(b^3-3ab*y))`. For `b=0,a!=0`,
with `C0=x^2*y^3+a^3`, the intersection has the eight listed generators in
the pivot. The controls `(y,B)` and `(y,x*C0^2)` have nonzero Jacobian at
`y=0` (respectively `-b^3` and `-a^6`, up to the fixed bracket convention),
though neither Jacobian is constant. Thus the ring membership and terminal
degree bounds do not alone close the same-array Keller equations.

For an unchanged actual pair, let `A=P∘lambda`, `B=Q∘lambda` in the degree
three cover, with `j=J_(u,c)(A,B)=-3*kappa`. The full chart derivation

```text
Dhat=(h*A*B_c-k*B*A_c) partial_u
    +(k*B*A_u-h*A*B_u) partial_c
```
obeys `Dhat(A)=h*j*A`, `Dhat(B)=k*j*B`, and `Dhat(A^k/B^h)=0`. The lift
`Dhat/j` is the same actual source Euler derivation on `K_source`, embedded
in `K_cover`. This preserves the ratio and the source/cover distinction.

The first missing implication on these residual strata is an exclusion (or a
full compatible construction) for the SAME `P,Q` satisfying the exact
intersection, both actual terminal degree bounds, and `J_(x,y)(P,Q)=kappa`
on every coefficient row. Neither intersection ring has supplied it. For
the field-transfer route, the first missing object is a stable function field
`K⊂K_cover` of a complete curve and a coordinate `T` for this actual
`Dhat/j`, with `D(K)⊂K`, `D(T)=1`, and a proved finite extension
`K_cover/K(T)`. Once supplied, the complete smooth model and the actual dual
form `omega` would still need all pole orders/residues at affine, exceptional,
and every infinity place, followed by the full membership test
`omega ∈ d L(D_omega)`. No candidate `K,T`, no dual form, and no complete
place/divisor certificate follows from the two intersection presentations.

Keep the unresolved split exact: `b!=0` includes pure cubic and mixed
quadratic-cubic beta; `b=0,a!=0` is pure quadratic beta. Do not import q=1
recurrences or infer a source selector. An exact primitive on a future curve
model would refute that no-slice adapter only; it would leave the same-array
route open. No W16 or JC2 conclusion is supplied.
