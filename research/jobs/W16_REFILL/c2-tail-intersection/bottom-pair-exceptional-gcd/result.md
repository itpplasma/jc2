# Common-root stratum of the nonzero-c2 bottom pair

26 September 2026. This capsule tests the common-root condition on the same
bottom coefficients `a_0,b_0`, retaining the endpoint equations, both
orientations, and the full-array context. The simple-common-root residual
stratum is compatible with the currently displayed first-row equations; the
listed data do not eliminate it. No full-array control or exclusion is claimed.

## Inherited exact system

Keep the same pair and normalization of
`c2-nonzero-full-array-20260925/result.md`: `P,Q in I`,
`J_(s,t)(P,Q)=kappa!=0`, even `d>=4`, coprime `h,k>=2`,
`p=dh`, `q=dk`, `w=d(hk-h-k)+2`, with prescribed nonzero top coefficients
`rho^h,rho^k`. Put

```text
r=b_0^h-a_0^k,
 c2=h*a_0*b_0'-k*b_0*a_0',
 b_0^(h-1)*c2=a_0*r'-k*r*a_0',
 a_0^(k-1)*c2=b_0*r'-h*r*b_0'.
```

The active branch has `a_0,b_0,c2,r'` nonzero polynomials. For every ordinary
row `n>=1`, the same-array power and Jacobian equations imply

```text
r'*a_n=a_0'*R_n-(h/n)*b_0^(h-1)*tau_n,
r'*b_n=b_0'*R_n-(k/n)*a_0^(k-1)*tau_n,
```
where `R_n=g_n-ell_n`, `tau_n=kappa*[n=1]-j_n`; for `n>w`, `g_n=0`.
The exact reversed power identity is `B^h-A^k=z^D G`, with reversed
index `m=dhk-n`; its rows in the overlap are these same ordinary power rows,
not independent conditions. Membership remains the complete row families
`H_j^P,H_j^Q` from the source packet. Both output orientations are retained:
swapping `P,Q` also swaps `h,k`, `p,q`, and the corresponding arrays and
requires the same equations with those labels exchanged. No orientation is
selected by setting either bottom coefficient to zero.

## Local test at a simple common root

Let `x=s-alpha`, and suppose `a_0(alpha)=b_0(alpha)=0` with both roots simple:
`a_0=A*x+O(x^2)`, `b_0=B*x+O(x^2)`, `A B !=0`. Then

```text
ord_alpha(r)>=min(h,k)>=2,
ord_alpha(r')>=min(h,k)-1>=1,
ord_alpha(c2)>=1.
```

Thus the endpoint formulas are regular and both sides vanish at `alpha`; they
force no contradiction at the root. In row `n=1`, the exact equations are

```text
r'*a_1=a_0'*g_1-h*kappa*b_0^(h-1),
r'*b_1=b_0'*g_1-k*kappa*a_0^(k-1).
```

Because `h,k>=2`, the power row gives `g_1(alpha)=0` automatically when both
bottom coefficients vanish. Each right side then has at least the required
simple zero from `r'`. This is necessary local compatibility, not proof of
polynomial divisibility by the full `r'` or of later rows. The first Jacobian
row is `kappa=a_0'*b_1-a_1*b_0'`; at `alpha` it reduces to
`kappa=A*b_1(alpha)-B*a_1(alpha)`, which can be nonzero. In particular, the
common-root hypothesis does not restore the excluded one-bottom-zero case.

This check is symmetric under the output swap. It uses neither coprimality of
`a_0,b_0` nor localization at `rho` or an endpoint coefficient. Complete
membership rows constrain global coefficient degrees, but the cited system
supplies no additional root order for `a_1,b_1` or for later row numerators.
The prescribed top rows and the entire reverse-power family remain coupled to
the same arrays; they have not been replaced by a truncated endpoint model.

## Disposition and next discriminator

**Scoped narrowing / unresolved block.** The simple-common-root case passes
the endpoint and `n=1` rootwise necessary conditions in both orientations.
The available equations do not establish divisibility of the higher
Cramer numerators by the full polynomial `r'`, nor compare their forced orders
with the complete membership bounds. Therefore this is not an existence
claim. A decisive continuation must impose the common factor on the actual
same arrays, use every `H` row and all ordinary/reversed power and Jacobian
rows including prescribed endpoints, and test the higher common-root
residual cells. No finite-prefix source exclusion, W16 promotion, or JC2
conclusion follows.
