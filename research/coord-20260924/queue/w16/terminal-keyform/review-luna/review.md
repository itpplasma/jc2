# Independent Luna Max review: W16 terminal key-form checkpoint

24 September 2026. Fresh independent proof reconstruction of the frozen
candidate. The frozen dependency hashes checked for this review all match.

## Verdict

**PASS WITH SCOPE.** No unsupported bridge occurs in the conditional
coefficient result below. The terminal key-form cases not excluded by the
stated degree argument remain open.

## Frozen object and reviewed scope

- Candidate `result.md` SHA-256: `62b0da392f4bcbbdea0b0a74bc5f8413db60b1019824e7f3a9edf3b998a6fc05`.
- Base commit: `ebd55100e6b40901b775978ea914ec3f994b92d2`.
- Uncommitted single-file patch SHA-256 from `freeze.json`: `7694387b26b3a4547aa330c538528bfd4671cbe7254a6be70517d1731fb27abf`.
- Candidate content and patch digests, base commit, and all nine frozen input hashes were checked.

The reviewed claim is conditional on the selected `q_chart=1,n=3,beta(s)=s`
chart carrier `K=C(s,t)=C(u,c)`, with `u=s^(-1)`, `c=s^3*t+s`,
`S=C[s,t]`, `T=C[u,c]`, `I=S intersect T=C[t,st,s^2*t,c]`, and
`P,Q in I`, `J_(s,t)(P,Q)=kappa != 0`. It assumes
`p=deg_t(P)=d*h`, `q=deg_t(Q)=d*k`, `gcd(h,k)=1`, `h,k>=2`, neither
`p` nor `q` divides the other,
`in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, and
`deg_s(r)<=3*d`, with `alpha,beta` nonzero constants. The premises imply
`d>0`; otherwise `p=q=0` and the source Jacobian would vanish.

## Reconstructed algebra

The coordinate substitution gives `t=u^3*c-u^2`. For
`F=sum_(i=0)^D f_i(s)t^i`, its coefficient of `c^j` after substitution is

```text
H_j(u)=sum_(i=j)^D (-1)^(i-j)*binom(i,j)*u^(2*i+j)*f_i(u^(-1)).
```

Thus `F in I` exactly when every `H_j` is a polynomial in `u`; setting each
negative-power coefficient to zero gives the candidate's stated all-degree
membership equations.

Put `lambda=beta^h/alpha^k` and `W=Q^h-lambda*P^k`. The top `t` terms
cancel, so `deg_t(W)<dhk`. If `W=0`, unique factorization in `C[s,t]` and
`gcd(h,k)=1` force `P=a*F^h`, `Q=b*F^k` for constants `a,b`, whence
`J(P,Q)=0`, a contradiction. Hence `W!=0`; also `W in I` since `I` is a
subring. The identity

```text
J(P,W)=h*kappa*Q^(h-1)
```

has right-hand degree `(h-1)*q`. The Jacobian degree bound
`deg_t(J(P,W))<=p+w-1` therefore yields
`w>=d*(hk-h-k)+1`. Coprimality and `h,k>=2` imply
`L=hk-h-k>=1`, so the stated lower bound and upper cancellation bound are
consistent.

At equality `w=d*L+1`, the coefficient of `t^(p+w-1)` is

```text
w*a_p'*gamma-p*a_p*gamma'
  =h*kappa*beta^(h-1)*r^(k*(h-1)),
```

where `a_p=alpha*r^h`. Dividing by `h*alpha*r^(h-1)` in `C(s)` gives
`w*r'*gamma-d*r*gamma'=C*r^(L+1)`, with
`C=kappa*beta^(h-1)/alpha != 0`.

If `deg_s(r)=d` and `N=deg_s(gamma)`, then for `N!=w` the leading
coefficient on the left is nonzero, giving degree `d+N-1`; equality with
the right degree `d*(L+1)` would force `N=d*L+1=w`, a contradiction. For
`N=w`, that leading term cancels, leaving left degree at most
`d+N-2=d*L+d-1`, strictly below the right degree `d*L+d`. Thus the claimed
equality subcase is impossible.

For `w>d*L+1`, the coefficient of `t^(p+w-1)` on the right is zero, so
`w*a_p'*gamma-p*a_p*gamma'=0`. This is equivalent to
`(a_p^w/gamma^p)'=0`; in characteristic zero the rational function is
constant. Unique factorization then makes `a_p` and `gamma` powers of a
common polynomial, with exponents reduced by `gcd(p,w)`. This is a
constraint, not a contradiction under the stated degree budget: if
`M=deg_s(r)`, degree comparison gives `deg_s(gamma)=w*M/d<=3*w`.

The lower-bound ODE also does not by itself exclude equality when `r` is
constant: `r=1` and `gamma=-(C/d)*s` solve it. The associated leading term
`gamma*t^w` is in `I` because `s*t` and `t` are in `I`; this is only
coefficient-level data, not a pair `P,Q` or a solution of the lower
coefficient equations.

The displayed `t^(p+w-2)` coefficient has exactly the two possible
maximal-index pairs `(p,w-1)` and `(p-1,w)`, so its four terms and right
side are correct. The coefficients of `W` remain constrained by
`W=Q^h-lambda*P^k`; the leading equation alone does not determine them.
For `F=sum_i a_i(s)t^i`, `G=sum_j b_j(s)t^j`, the coefficient of `t^N`
in `J(F,G)` is
`sum_(i+j=N+1)(j*a_i'*b_j-i*a_i*b_j')`, confirming the candidate's
all-degree Jacobian coefficient formula.

## First bad bridge and surviving suffix

**First bad bridge: none in the reviewed conditional scope.** The bound,
equality ODE, strict-inequality constraint, next coefficient identity, and
full coefficient systems are valid. The residual cases require further
coefficient equations together with exact `I`-membership, or an exact pair.

## Nonclaims

This proof does not establish actual normalizer-chart admission or transfer
to `q>1`, and it proves no unrestricted JC2 conclusion. It constructs no
exact pair. Since `s=1/u` is not in `T`, `I` is proper in `S`; any exact
pair in `I` would therefore fail to generate `S` and would be noninvertible.
It makes no literal `C[P,Q]`-integrality claim; indeed, a monic
equation for `u=1/s` over `C[P,Q] subset S` would make `u` integral over
the normal ring `S`, contradicting `u notin S`. The conditional algebraic
calculation does not remove the independent chart-admission gap.
