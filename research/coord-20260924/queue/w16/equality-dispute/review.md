# Independent Luna Max audit: W16 equality-residual dispute

24 September 2026. Fresh reconstruction from the frozen coefficient source.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** The equality-residual packet's one-root
lemma for `0<M<d`, its stated next-coefficient deductions, and its three
`I`-membership bounds follow from the frozen conditional hypotheses. The
prior Luna Low review's central degree objection is incorrect: it used the
wrong degree for the ODE's right side.

## Frozen scope and provenance

- Equality-residual candidate: `research/coord-20260924/queue/w16/equality-residual/result.md`, SHA-256 `d42ccf554c2363afaa1af789e5bdeded7324a4d43fdcea4f79f606481cb1fc1c` (matches its freeze).
- Equality-residual freeze: SHA-256 `dd528d4667475462e74c90126cc182a87b3ef078a84c0530ac66767c14827e95`; pinned base `8c323cc2c1ef730da32a274d1510796bc0b1d03d`; recorded single-file patch digest `cd96636f7ac5a72af1f7898da28ebed9d3e38eee041854b6f7a2cfaee1c96647`. The base commit exists. The reviewed input files are uncommitted and are pinned by content hashes.
- Terminal-keyform source: `research/coord-20260924/queue/w16/terminal-keyform/result.md`, SHA-256 `62b0da392f4bcbbdea0b0a74bc5f8413db60b1019824e7f3a9edf3b998a6fc05` (matches its freeze).
- Terminal-keyform independent review: `research/coord-20260924/queue/w16/terminal-keyform/review-luna/review.md`, SHA-256 `4df5b6a8651b3d32ec957a2ab3fff6c1570b412ea3a1f4dffc944465cdaa9479` (matches the equality-residual freeze input).
- Terminal-keyform freeze: SHA-256 `51bf22899ed32fe105dc05eda682750f24aeefb2927204dc6517f9cbd413fdb3`; pinned base `ebd55100e6b40901b775978ea914ec3f994b92d2`; recorded single-file patch digest `7694387b26b3a4547aa330c538528bfd4671cbe7254a6be70517d1731fb27abf`.
- Disputed prior review: `research/coord-20260924/queue/w16/equality-residual/review-luna-low/review.md`, SHA-256 `940a57c2fcee88e7c3f8fbe1169b6372dad610da383ff1e14472c1db55e337f5`.
- The audit ran at repository HEAD `fe54e21dc6a116586c2bb6ea8b8cf4fd8297f2a0`. The equality packet is untracked and the worktree has unrelated edits; no such state is used as a substitute for the frozen content hashes above.

Scope is the equality case in the selected `q_chart=1,n=3,beta=s` chart, with
`S=C[s,t]`, `T=C[u,c]`, `u=s^(-1)`, `c=s^3*t+s`, and `I=S intersect T`.
Assume the exact premises in the frozen terminal-keyform packet, then
`w=dL+1`, `M=deg_s(r)<d`, and `M>0`. This is conditional coefficient algebra;
it establishes no chart admission, `q>1` transfer, literal integrality, or
unrestricted JC2 conclusion.

## Reconstructed top equation and degree step

The source uses `J(F,G)=F_s*G_t-F_t*G_s`,
`W=Q^h-lambda*P^k`, `J(P,Q)=kappa!=0`,
`p=dh`, `q=dk`, `a_p=alpha*r^h`, `b_q=beta*r^k`, and
`L=hk-h-k`. Direct differentiation gives

```text
J(P,W)=h*kappa*Q^(h-1).
```

At lower-bound equality, `p+w-1=(h-1)q`. The coefficient of this top
`t`-power is

```text
w*a_p'*gamma-p*a_p*gamma'
  = h*kappa*beta^(h-1)*r^(k*(h-1)).
```
Substituting `a_p=alpha*r^h`, dividing by `h*alpha*r^(h-1)` in `C(s)`,
and using `k*(h-1)-h+1=L+1` gives exactly

```text
w*r'*gamma-d*r*gamma'=C*r^(L+1),  C=kappa*beta^(h-1)/alpha != 0.
```

Let `N=deg_s(gamma)`. The right side has degree `M*(L+1)`, since
`deg_s(r)=M`; it does not have degree `d*(L+1)` unless `M=d`. If the leading
terms on the left do not cancel, its degree is `M+N-1`, so equality forces
`M+N-1=M*(L+1)`, hence `N=ML+1`. Cancellation would require

```text
N=w*M/d=ML+M/d,
```
which is nonintegral for `0<M<d`. Thus the author packet's degree conclusion
is valid. The prior review's first bad bridge is replacing the right-side
degree `M*(L+1)` by `d*(L+1)` and consequently reporting `N=dL+d-M`.
That substitution does not follow from the frozen ODE.

## One-root rigidity

At any root `s0` of `r` of multiplicity `m` (`1<=m<=M<d`), let
`n=ord_s0(gamma)`. Locally, the leading coefficient of the left side is
proportional to `w*m-d*n`. Its vanishing would require
`n=wm/d=mL+m/d`, not an integer. Thus the local order is `m+n-1`. The right
side has order `m*(L+1)`, forcing `n=mL+1`.

If `r` has `v` distinct roots, their forced zeros use total degree
`sum(m_i*L+1)=ML+v` in `gamma`. Since the already established degree is
`N=ML+1`, `v<=1`; a positive-degree polynomial over `C` has a root, so `v=1`.
`gamma` has no further zeros and its full degree is the forced order at that
root. Therefore

```text
r=a*(s-s0)^M,  gamma=b*(s-s0)^(ML+1).
```
Substitution into the ODE gives
`(wM-d(ML+1))*a*b=C*a^(L+1)`. Since `w=dL+1`, the scalar on the left is
`M-d`, hence `b=C*a^L/(M-d)`. This proves the full stated one-root lemma.

## Next coefficient deductions

The coefficient of `t^(p+w-2)` in `J(P,W)` has precisely the index pairs
`(p,w-1)` and `(p-1,w)`, giving the four displayed terms in the packet. Its
right side is the coefficient of degree `(h-1)q-1` in
`h*kappa*Q^(h-1)`, namely
`h*kappa*(h-1)*b_q^(h-2)*b_(q-1)`, because
`p+w-2=(h-1)q-1`.

At `s0`, `a_p=alpha*r^h` vanishes to order `hM>=2` and `gamma` vanishes to
order `ML+1>=2` (`L>=1`). Thus every left term vanishes there, regardless of
the values of `a_(p-1)` and `g_(w-1)`. If `h=2`, the right side reduces to
`2*kappa*b_(q-1)(s0)`, so `b_(q-1)(s0)=0`. For `h>=3` it vanishes already
because `b_q(s0)=0`, and yields no such condition.

Likewise `J(Q,W)=lambda*k*kappa*P^(k-1)`. At degree
`q+w-2=(k-1)p-1`, the right coefficient is
`lambda*k*kappa*(k-1)*a_p^(k-2)*a_(p-1)`. The left terms vanish at `s0`
using `ord_s0(b_q)=kM>=2` and `ord_s0(gamma)>=2`. Therefore `k=2` forces
`a_(p-1)(s0)=0`; `k>=3` gives no condition from this evaluation. These are
valid necessary conditions, not contradictions.

## Exact membership bounds

For `F=sum_(i=0)^D f_i(s)t^i`, substitution `t=u^3*c-u^2` gives the exact
coefficient

```text
[c^(D-1)]F(u^(-1),u^3*c-u^2)
 = u^(3D-3)*f_(D-1)(u^(-1)) - D*u^(3D-1)*f_D(u^(-1)).
```
When `deg_s(f_D)<3D-1`, the second summand contains only positive powers of
`u`; it cannot cancel a negative power from the first. Since `F in I`, that
coefficient is polynomial in `u`, forcing `deg_s(f_(D-1))<=3D-3`.

Here `deg(a_p)=hM<p` and `deg(b_q)=kM<q`. Also
`deg(gamma)=ML+1<w=dL+1` because `M<d`. Each strict inequality implies the
needed `<3D-1` hypothesis for its corresponding top coefficient. Applying the
formula to `P`, `Q`, and `W` proves exactly

```text
deg_s(a_(p-1))<=3p-3,
deg_s(b_(q-1))<=3q-3,
deg_s(g_(w-1))<=3w-3.
```
These are literal `I=S intersect T` consequences, compatible with the root
vanishing conditions.

## First defect and surviving suffix

**First bad bridge in the candidate: none in the reviewed scope.** The first
defect is in the prior Luna Low review's degree comparison: it assigns degree
`d*(L+1)` to `C*r^(L+1)` despite the frozen hypothesis `deg(r)=M<d`.
The prior review's root-order, next-coefficient, and membership arguments were
otherwise conditional on its incorrect degree conclusion; with the corrected
`N=ML+1`, the candidate's full one-root deduction and those stated
consequences follow as reconstructed above.

The full lower Jacobian coefficient system and lower `H_j` membership
equations remain unevaluated. The packet proves necessary conditions for the
`0<M<d` equality residual, but neither excludes it nor constructs a full
`P,Q` pair. `M=0` and the independent chart-admission and transfer questions
are outside this result.
