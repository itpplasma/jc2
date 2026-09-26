# Marked ODE roots cannot be content roots

26 September 2026. **Full-system scoped exclusion.** In the selected strict
delta-one carrier, no marked ODE root can be a content root: specializing
the complete power identity and constant-Jacobian identity to the same fibre
already contradicts either one-output-zero case. This keeps `kappa!=0` and
uses the full polynomial identities, not a finite prefix. The forced
correction `Z` and ODE root-shape restrictions are compatible necessary
conditions but are not needed for this stronger fibre separator.

## Same-array setup and arithmetic intersection

Assume one unchanged `P,Q in I` satisfy `J_(s,t)(P,Q)=kappa!=0`,
`p=dh`, `q=dk`, `h,k>=2`, `gcd(h,k)=1`, the selected strict delta-one
leading-form hypotheses, the exact identity

```text
B^h-lambda*A^k = z^D G,
```

every coefficient of that identity, every coefficient of the exact Jacobian
identity, and all literal `I`-membership rows. Write `r` for the common
leading source polynomial, `M=deg_s(r)<=3d`, and `S` for the nonzero
polynomial in the reviewed necessary ODE `2*S*Z' + S'*Z = eta != 0`.
The order-zero Jacobian row gives the same root support for `S` and `r`. At
each such root `a_i`, set `m_i=ord_(a_i)(r)` and `nu_i=ord_(a_i)(S)`. The
selected-carrier relation is

```text
d*nu_i = 2*m_i,       N=deg(S)=sum nu_i=2*M/d.
```

Retain the source filter `gcd(d,M)>=3`. The ODE classification permits
positive-degree multiplicity shapes `[1]`, `[3]`, `[4]`, `[3,1]`, `[5]`,
`[6]`, `[5,1]`, `[3,3]`, `[4,1,1]`; degree two is impossible, and in
`[4,1,1]` the simple roots are symmetric about the fourfold root.

The intersection with the source filter is: if `d` is odd, `N` is even,
every `nu_i` is even, and only `[4]` or `[6]` survive; then `gcd(d,M)=d`
and `d>=3`. If `d` is even, `gcd(d,M)=d` for even `N` and `d/2` for odd
`N`, so the thresholds are `d>=4` and `d>=6`, respectively. These
restrictions all refer to this same `r,S` pair.

## Full same-array fibre separator

Assume the unchanged `P,Q` satisfy all coefficient rows of the exact
same-pair system, in particular

```text
Q^h-lambda*P^k = t^w G,       J_(s,t)(P,Q)=kappa in C*,
```

with `lambda!=0` and strict delta-one `w=d(hk-h-k)+2`. The source filter
already retained above gives `d>=3`. Put `L=hk-h-k` and
`K=max(h,k)`. Coprimality and `h,k>=2` give `K>=3`. If
`min(h,k)=2`, then `L=K-2`. If `m=min(h,k)>=3`, then
`L-K=(m-2)K-m`; when `m=3`, coprimality forces `K>=4`, so
`L-K=K-3>=1`, while for `m>=4`, `K>=m` gives
`L-K>=m(m-3)>0`. Thus always `L>=K-2`, and

```text
w-K = d*L+2-K >= d*(K-2)+2-K = (d-1)*(K-2)>0.
```

Therefore `w>K=max(h,k)`, proving both `w>h` and `w>k` from the retained
source filter and the exact coprime exponent bounds. The weaker estimate
`w>=5` alone would not imply those inequalities.

At a marked content root `s=a`, precisely one output vanishes as a polynomial
in `t`. If `P(a,t)=0`, then the specialized Jacobian is

```text
P_s(a,t)*Q_t(a,t)=kappa.
```

Both factors lie in `C[t]`, whose units are nonzero constants, so `Q_t(a,t)`
is a nonzero constant and `Q(a,t)=ct+e` with `c!=0`. The full power
identity specializes to `Q(a,t)^h=t^wG(a,t)`. Its right side is divisible
by `t^w`; since `w>=5>h`, this forces `Q(a,t)` to vanish to order at least
`ceil(w/h)>=2` at `t=0`, contradicting its nonzero constant derivative.

If `Q(a,t)=0`, the specialized Jacobian instead gives
`-P_t(a,t)*Q_s(a,t)=kappa`, hence `P_t(a,t)` is a nonzero constant.
But the full power identity gives `-lambda*P(a,t)^k=t^wG(a,t)`. Since
`w>k`, it forces `P(a,t)` to vanish to order at least two at `t=0`, again
contradicting the derivative. Thus neither endpoint is possible, regardless
of whether `a` is a simple or multiple root of `S`.

This argument uses the complete power and Jacobian identities for the same
`P,Q`; all higher power/Jacobian rows and every literal membership row are
still imposed, so the exclusion applies a fortiori to the full system. The
membership rows need not be specialized further. In particular no exact
prefix with a marked content root can exist. `Z=eta/s^2` (for the displayed
`S=s^3(s-1)` control profile) or the general forced ODE cannot restore the
excluded fibre. The no-content boundary `Pi=1` is unaffected. No source
admission, universal coverage, reciprocal-integrality suffix, W16 or JC2
conclusion follows.


## Scope boundary

The forced correction and ODE root shapes remain necessary conditions on the
same arrays, and the complete power, Jacobian, and literal membership systems
remain imposed. The two specialized full identities already rule out the
marked content fibre, so there is no exact prefix falsifier with such a root.
If `Pi=1`, no content root exists to mark; that boundary remains separate.
No source admission, universal coverage, reciprocal-integrality suffix, W16
or JC2 conclusion follows.
