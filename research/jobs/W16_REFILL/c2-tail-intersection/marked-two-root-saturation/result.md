# Marked-root saturation audit after the first support cut

26 September 2026. This capsule checks whether the cited endpoint and first-cut equations, together with the literal coefficient-degree budget, already force an over-budget simultaneous vanishing at the two marked roots. They do not. The audit narrows the root-only route; it does not decide existence or exclusion for the full arrays.

## Scope and inherited equations

Keep the same pair and marked coordinate from `c2-nonzero-full-array-20260925/result.md`: `P,Q in I`, `J_(s,t)(P,Q)=kappa != 0`, even `d>=4`, coprime `h,k>=2`, `p=dh`, `q=dk`, `L=hk-h-k`, `w=dL+2`, and

```text
S = sigma*(s-a)^3*(s-b),  a != b,
rho = gamma*S^(d/2),
in_t(P)=rho^h*t^p,  in_t(Q)=rho^k*t^q.
```

No change of the marked coordinate or normalization of either root is made. The first zero-support equation is the already established row `n=w+1` in `support-cut-continuation-20260925/result.md`:

```text
r'*a_(w+1) = -a_0'*ell_(w+1) - (h/(w+1))*b_0^(h-1)*tau_(w+1),
r'*b_(w+1) = -b_0'*ell_(w+1) - (k/(w+1))*a_0^(k-1)*tau_(w+1).
```

Here `r=b_0^h-a_0^k != 0` and `c2 != 0`. Literal membership gives the coefficientwise global bounds

```text
deg(a_n) <= p+2*n,   deg(b_n) <= q+2*n,
deg(g_n) <= w+2*n   (W has actual t-degree w).
```

For `W`, the cited endpoint argument sharpens the bound on its bottom coefficient to `deg(g_0)<=w-1`. Separately, the prescribed reversed top coefficient `G_0=g_w` has degree `2w` exactly.

## Simultaneous marked-root count for the prescribed leading coefficient

Set `M=dL/2+1=w/2`, an integer. The required reversed top coefficient is

```text
G_0 = delta*rho^L*S = delta*gamma^L*S^M.
```

Therefore its orders at the distinct marked roots are exactly

```text
ord_(s=a)(G_0)=3*M=3*w/2,
ord_(s=b)(G_0)=M=w/2.
```

Their sum is `2w`. Since `deg(S)=4`, `deg(G_0)=4M=2w`; the two marked-root orders use exactly the full degree of this prescribed coefficient. Thus simultaneous saturation at these two roots is compatible with the global degree budget at the top row and leaves no excess order to exploit there. This is an equality, not an obstruction.

## What the first later tail row does not yet supply

The `n=w+1` equations above have divisor `r'(s)`, and their right sides involve the same bottom arrays and the lower-row expressions `ell_(w+1), tau_(w+1)`. The cited inputs give no vanishing order of either right side at `a` or `b`, no requirement that `r'(a)r'(b)=0`, and no lower bound on the orders of `a_(w+1)` or `b_(w+1)` there. The marked-root multiplicities of `G_0` constrain the top reversed coefficient only; they do not transfer to these ordinary tail coefficients by the displayed recurrence alone.

In particular, evaluating the two equations at `a,b` is not a valid CRT saturation argument unless additional same-array rows first establish root divisibility of the two numerators (or establish root orders of `r'` and the quotients). Such a result must be derived while retaining the actual `a_0,b_0`, rather than choosing root-normalizing coordinates. The degree budgets for `a_n,b_n` cannot presently be compared to a forced combined root order.

## Disposition and next falsifier

**Scoped block / method narrowing.** The supplied endpoint and first-cut results prove that the prescribed top coefficient exactly meets the two-root degree budget, but they do not determine whether the later tail equations have simultaneous solutions. The proposed inference “finite local jets at both roots exceed the global degree budget” is not established by these inputs. No full-array control, all-`d` no-go, or W16/JC2 conclusion is claimed.

Next falsifier: on the unchanged arrays, derive from the rows `n=w+1,w+2,...`, the full delayed power relation, and the Jacobian rows explicit orders at both `a` and `b` for the same tail numerators or quotients; then test whether their sum exceeds the corresponding literal bound `p+2*n` or `q+2*n`. A finite jet calculation without those global row implications does not settle this test.

Verifier/review status: hand derivation only; no capsule verifier or independent review was supplied or run. The degree/order count above follows directly by factoring the given `S` and uses no root normalization.
