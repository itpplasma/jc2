# Independent Luna Low review: diagonal nonpower third row

**Decision: PASS WITH SCOPE.** The stated next Jacobian coefficient, its substitution under `Z=0`, and the whole-array q=2 membership filter are correct under the frozen hypotheses. No bad bridge found in this one-row claim.

## Independent coefficient audit

Write `P_i(X)` and `Q_j(X)` for the coefficient of `Y^(p-i)` and `Y^(s-j)`. In `{P,Q}=P_X Q_Y-P_Y Q_X`, a pair `(i,j)` contributes at `Y^(p+s-i-j-1)`. Thus the coefficient at `Y^(p+s-3)` uses exactly `i+j=2`:

- `(0,2)` gives `(s-2)a'D-paD'`;
- `(1,1)` gives `(s-1)A'B-(p-1)AB'`;
- `(2,0)` gives `s b C'-(p-2)Cb'`.

This confirms the displayed `J_2` signs and indices for the declared orientation. Since `p=dh`, `s=dk`, and the inherited profile has `h,k>=2`, `p+s-3>0`; the coefficient of a constant Jacobian there must vanish. This is indeed the first row after the two higher rows at exponents `p+s-1` and `p+s-2`.

Substitute `B=lambda rho^(k-h)A`, with `lambda=k gamma/(h alpha)`. Differentiating this polynomial identity in the rational function field gives

`B'=lambda rho^(k-h)A' + lambda(k-h)rho^(k-h-1)rho'A`.

The middle pair becomes

`lambda[(s-p)rho^(k-h)A'A -(p-1)(k-h)rho^(k-h-1)rho'A^2]`,

which agrees with both displayed forms of `K`. This substitution divides by neither `A` nor `B`, so the `A=B=0` stratum remains included; there `J_2` is homogeneous linear in `C,D`, and `C=D=0` solves it.

For `k<h`, put `t=h-k>0`. Polynomiality of `B=lambda A/rho^t` implies `A=rho^t E` for a polynomial `E`. Then `rho^-t A'A` and `rho^(-t-1)rho'A^2` are polynomials (substitute `A=rho^t E` in each expression). At roots of `rho`, the original uncombined `A'B,AB'` form is also well-defined and avoids splitting rational summands. No root-multiplicity restriction beyond the inherited relation is introduced.

## Membership and scope

The exact q=2 adapter states the weight decomposition criterion for each integer weight `n`: `c_n(-z)=(-1)^n c_n(z)`, and for `n>0`, `(z+1)^ceil(n/2)` divides `c_n(z)`, with no added condition for `n<=0`. The packet correctly applies this to the complete `P` and `Q` arrays, summing all monomials of a given weight before the divisibility test. Applying it to isolated row coefficients would not in general be justified; the packet expressly avoids that. The criterion is the exact membership adapter’s condition, not a new per-root condition.

The conclusion is appropriately limited to the kernel of this coefficient row together with full-array membership. It does not establish emptiness of that kernel, a forbidden later weight, a full constant-Jacobian obstruction, an admitted source chart, or a global Keller/JC2 conclusion. The two-boundary result is only a jet control, and its erratum only corrects a lower-degree estimate without affecting that scoped role. The B2 adapter identifies a ring and Poisson structure without admitting the chart or excluding arbitrary bracket-one pairs.

## First bad bridge

None within the packet’s stated conditional scope. The next unresolved obligation remains the next Jacobian coefficient and its interaction with all remaining full-array membership conditions.
