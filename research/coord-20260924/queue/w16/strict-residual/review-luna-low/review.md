# Independent Luna Low proof audit: W16 strict residual

24 September 2026. Frozen coefficient characterization audit.

## Verdict

**PASS WITH SCOPE.** The exact coefficient characterization and stated
restrictions check out under the conditional hypotheses below. They do not
exclude the strict residual and do not construct a full pair.

## Frozen object and reviewed scope

The `result.md` SHA-256 matches `freeze.json`:
`22bc4a8f53e8527ce1f03e51f457ff024066246e6080b2a30bfb592742f4fd8f`.
The candidate patch digest also matches:
`09741307476412eeaf08f7e00aa45bfecbf12e6a57631432dcaadce0b93285c7`.
The recorded base commit is `8c323cc2c1ef730da32a274d1510796bc0b1d03d`.
The current checkout HEAD has advanced to `6cdccdc2611b20551593bf18bbd636d129f2737c`;
I verified the recorded PLAN.md and proof-graph.yaml hashes by reading them
from the frozen base commit. Every other listed dependency hash matches its
current frozen packet file. Thus the working-tree drift does not invalidate
the pinned inputs.

Scope is conditional on `q=1,n=3,beta=s`,
`S=C[s,t]`, `T=C[u,c]`, `u=1/s`, `c=s^3*t+s`,
`I=S intersect T=C[t,st,s^2*t,c]`, `P,Q in I`, and
`J_(s,t)(P,Q)=kappa in C*`. It also assumes
`p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`,
`in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, and
`deg_s(r)<=3d`, with nonzero leading constants. No chart admission,
`q>1` transfer, target-only descent, or unrestricted JC2 conclusion is
reviewed or implied.

## Reconstructed identities

Let `lambda=beta^h/alpha^k`, `W=Q^h-lambda*P^k`,
`L=hk-h-k`, `delta=w-(dL+1)`, and `D=dhk-w`. The previously reviewed
strict bounds give `1<=delta<=d(h+k)-2` and `D>=1`, whence
`D+delta=d(h+k)-1`.

With `z=t^(-1)`, write
`P=t^p A(s,z)`, `Q=t^q B(s,z)`, `W=t^w G(s,z)`, padding coefficient
series by zero. Then `A_0=alpha*r^h`, `B_0=beta*r^k`, and `G_0` is the
nonzero leading coefficient of `W`. Direct substitution gives the exact
polynomial identity

```text
B^h-lambda*A^k = z^D*G.
```

From `J(P,W)=h*kappa*Q^(h-1)` and the stated Jacobian convention,
`P_s W_t-P_t W_s`, direct differentiation gives

```text
A_s*(wG-zG_z) - (pA-zA_z)*G_s
    = h*kappa*z^delta*B^(h-1).
```
The exponent difference is
`p+w-1-q(h-1)=w-dL-1=delta`. Thus the coefficient at order `delta` is
`h*kappa*B_0^(h-1)` and all smaller orders vanish. For the coefficient at
order `r`, the left side is
`sum_(i+j=r) ((w-j) A_i' G_j-(p-i) A_i G_j')`, as claimed.

At order zero this becomes
`w*A_0'*G_0-p*A_0*G_0'=0`, equivalently
`(G_0^p/A_0^w)'=0`. Since `C[s]` is a UFD and the reduced exponents
`p/g,w/g`, `g=gcd(p,w)`, are coprime, it follows that
`A_0=a V^(p/g)`, `G_0=b V^(w/g)` for a polynomial `V` and nonzero
constants. Comparing `A_0=alpha*r^h` degrees gives
`deg V=g*deg(r)/d`; hence `d | g*deg(r)` and
`deg G_0=w*deg(r)/d<=3w`. This is compatible with the stated budget.
Also `A_0` is a pth power exactly when `r` is a dth power up to a
nonzero constant.

## Next coefficient

For `delta>=2`, order one has zero right side. Substituting
`X=G_1/G_0`, `Y=A_1/A_0`, and `Z=X-(w/p)Y`, and using
`G_0'/G_0=(w/p)A_0'/A_0`, gives

```text
p Z' + (A_0'/A_0) Z=0,
Z=C*A_0^(-1/p).
```
This is a rational identity. If `A_0` is not a pth power, a nonzero
rational `Z` would make `A_0` a pth power in `C(s)` and then in `C[s]`
(integral closure), so `C=0`. If `A_0` is a pth power, the additional
solution is possible at this order. Neither case determines a full pair.

For `delta=1`, order one is instead
`E_1=h*kappa*B_0^(h-1)`. The resulting equation is

```text
p Z' + (A_0'/A_0) Z
 = -h*kappa*B_0^(h-1)/(A_0*G_0),
```
which agrees with the packet's expression after substituting `B_0`.
There is no homogeneous order-one constraint in this case.

## Exact intersection membership

The coordinate inverse is `t=u^3*c-u^2`. For
`F=sum_(i=0)^D f_i(s)t^i`, its coefficient of `c^j` after substitution is

```text
H_j(u)=sum_(i=j)^D (-1)^(i-j) binom(i,j) u^(2i+j) f_i(1/u).
```
Thus `F in I=S intersect T` iff every `H_j` is in `C[u]`; the packet's
all-coefficient condition is exact. It applies independently to P and W
(and also Q).

The packet's first two derived degree constraints are valid but deliberately
loose. `H_D` gives `deg f_D<=3D`. From `H_(D-1)`, one gets the sharper
`deg_s(s^2 f_(D-1)-D f_D)<=2D+1`. In this application `p,w>=2`, so
`2D+1<=3D-1`; consequently the reported `3D-1` bound follows. Applying it
to P and W yields the stated bounds for `R_P` and `R_W`; algebraically
`Z=(1/s^2)*(R_W/G_0-(w/p)R_P/A_0)` follows from their definitions.
These necessary coefficient bounds do not force an obstruction.

## First bad bridge and surviving suffix

**First bad bridge: none in the reviewed conditional characterization.**
The strict-degree expansions, delay/cancellation relation, common-power
factorization, rational next-coefficient equation, and exact membership
conditions are valid. The lower coefficient equations remain coupled by
`B^h-lambda*A^k=z^D G`, the Jacobian identity, and all `H_j` conditions.

## Nonclaims

No full `P,Q` pair is constructed; no strict-case exclusion follows. The
top and next coefficient restrictions alone are not an all-degree argument.
No inference is made about normalizer-chart admission, literal
`C[P,Q]`-integrality, target-only descent, `q>1`, or unrestricted JC2.

## Reopening condition

Reopen the exclusion route only with a verified argument using the full
coupled coefficient and membership system to rule out every strict solution,
or with an exact full pair satisfying all frozen hypotheses. A finite jet,
common-power relation, or the `r=1` equation alone does not meet this
condition.
