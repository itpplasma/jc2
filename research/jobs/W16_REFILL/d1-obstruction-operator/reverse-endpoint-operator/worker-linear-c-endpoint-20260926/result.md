# Linear-C endpoint stratum: same-array status

26 September 2026. Consumer `W16_INTEGRALITY`. **Precise block; no full-array
exclusion or lift.** This note keeps the marked source ring
`I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, and one common finite pair `P,Q` with
complete arrays. It makes no q>1/source-cover transfer and uses no withdrawn
d=1,p=2,q=3 exclusion.

Put `W=Q^h-lambda*P^k`, `p=dh`, `q=dk`,
`w=d(hk-h-k)+2`, and write
`P=sum a_j(s)t^j`, `Q=sum b_j(s)t^j`, `W=sum g_j(s)t^j`. Set
`f=a_0`, `g=b_0`, `u=a_1`, `v=b_1`, `r=g^h-lambda*f^k`, and
`z=g_1`. On the complete power-support system, `z` is constrained by its
literal row

```text
z = h*g^(h-1)*v - lambda*k*f^(k-1)*u.
```

The exact low endpoint equations for `J(P,Q)=kappa in C*` are

```text
f'*v-u*g' = kappa,
f'*z-u*r' = h*kappa*g^(h-1),
g'*z-v*r' = lambda*k*kappa*f^(k-1).
```

Under complete q=1 power support, the full Jacobian condition reduces to
`C0=kappa` and
`C1=2*f'*b_2+u'*v-u*v'-2*a_2*g=0`; the reversed endpoint is then the
dependent value `h*g^(h-1)*kappa`. Thus it cannot supply another separator.
The divisibilities by `r'` in the last two equations must retain `z`; setting
`z=0` would discard the actual coefficient row and is not valid.

On the saturated linear-Wronskian locus
`h*f*g'-k*g*f'=ell*(s-xi)`, `ell!=0`, split first by whether `f,g` share
the simple root `xi` or are coprime. In the shared-root stratum,
`f=(s-xi)F`, `g=(s-xi)G`; the endpoint divisibilities vanish at the common
root to the displayed orders and yield no contradiction there. In the
coprime stratum, any root of either endpoint polynomial is handled by the
same two divisibilities, but no all-roots contradiction follows from them.
The potentially permitted double-root-at-`xi` case must stay as its own
stratum: division by `f` or `g`, or assuming all endpoint roots are simple,
would lose it. These endpoint equations therefore narrow but do not eliminate
any of the three required strata.

The finite endpoint/member control already in this exact job has prescribed
top endpoints, every literal H row, `C0=1`, and linear bottom Wronskian, yet
its direct same-pair power defect has exact t-degree 16 while the target is
`w=5`. It is an exact counterexample to automatic lifting from those endpoint
jets and membership rows to complete support. The separate full-support
member control has `C0=0`; combining these two controls would change the pair
and proves nothing about a nonzero-J full array. Consequently the remaining
test is simultaneous feasibility on one pair, including every power row,
`C0!=0`, `C1=0`, all literal H rows, and both actual endpoints, with the
shared-simple-root, coprime, and possible double-root cases retained.

No uniform exclusion or full-array solution is established here. A finite
prefix or the degree-16 defective control cannot decide that simultaneous
system; source admission, literal-ring integrality, W16 closure, and JC2 are
outside this result. Any decisive claim still requires fresh independent Luna
review before promotion.
