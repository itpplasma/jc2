# Later marked-root orders: recurrence gives no excess

26 September 2026. **Scoped block.** In the selected `[3,1]`, `delta=1`,
`c2!=0` same-array system, the later target-zero rows yield exact
root-valuation conditions, but the available hypotheses give no marked-root
vanishing beyond the prescribed top coefficient. The degree budget therefore
supplies no contradiction by this route.

Keep the same arrays and notation as the frozen nonzero-`c2` packet. For each
`n>w`, put

```text
N^P_n = -a_0'*ell_n-(h/n)*b_0^(h-1)*tau_n,
N^Q_n = -b_0'*ell_n-(k/n)*a_0^(k-1)*tau_n.
```

The exact recurrence is `r'*a_n=N^P_n`, `r'*b_n=N^Q_n`. At a marked root
`x in {a,b}`, let `e_x=ord_x(r')`, taking `e_x=0` if `r'(x)!=0`. Necessary
local conditions are precisely

```text
ord_x(N^P_n) >= e_x,   ord_x(N^Q_n) >= e_x,
ord_x(a_n) = ord_x(N^P_n)-e_x,
ord_x(b_n) = ord_x(N^Q_n)-e_x,
```

with the usual infinite order for the zero polynomial. Thus the equations
force no positive order in either later array coefficient when `r'(x)!=0`;
when `r'(x)=0`, they require only the order already contributed by `r'`.
They do not force `ord_x(a_n)` or `ord_x(b_n)` to exceed that denominator
order. The unknown lower-prefix quantities `ell_n,tau_n` have no stated
positive order at a zero of `S`.

For literal membership, the available projections are upper bounds
`deg(a_n)<=p+2n` and `deg(b_n)<=q+2n`. No positive marked-root orders for
these coefficients follow from those upper bounds. Even if additional orders
were proved, a contradiction would require their total to exceed the
corresponding degree bound; the recurrence supplies no such lower bound.

The prescribed top coefficient is `g_w = const*S^(w/2)` in this profile,
so its orders `3w/2` and `w/2` sum to its full degree `2w`: there is no
excess at the top row. The subsequent rows have `g_n=0`, but contain
`ell_n,tau_n` from the full lower prefix, rather than a fixed multiple of
`g_w`; the support condition alone does not transport those top orders into
the numerators `N^P_n,N^Q_n`.

The endpoint system gives identities involving `a_0,b_0,r,r',c2`, but no
identity locating a zero of `r'` at a root of `S`. The already recorded
`d=4` endpoint control has `S=s^3(s-1)` and `r'=-3s^2+2s+2`, nonzero at
both marked roots, while satisfying the endpoint equations with `c2=-s-3`.
This is only a finite endpoint control, not a full pair; it demonstrates that
the endpoint identities themselves do not supply the missing coincidence.

**Precise block.** To turn these recurrences into excess marked-root orders
requires a new lemma coupling the leading divisor `S` to the lower-prefix
numerators (or to `r'`) for every actual full pair. No such bridge is present
in the scoped hypotheses or cited endpoint equations. Without it, comparing
the derived lower orders with the membership degree budgets proves nothing
beyond the saturated top-row equality. This does not rule out an obstruction
from the complete power, Jacobian, and membership system, and gives no
full-array verdict or W16/JC2 conclusion.
