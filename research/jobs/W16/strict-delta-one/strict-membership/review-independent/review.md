# Independent review: W16 delta-one exact coefficient system

**VERDICT: PASS WITH SCOPE.** The packet correctly encodes the common-power identity, the complete Jacobian identity and its coefficient rows, and literal membership in the selected intersection ring for one unchanged pair. It does not solve or exclude that system.

## Freeze and reviewed scope

The reviewed result is `research/jobs/W16/strict-delta-one/strict-membership/result.md`, SHA-256 `7c80b8270331c9b4573b4feb77665400b50f4b26564fa9b39ce0f3c2c27ccc39`; its candidate patch SHA-256 is `4ad80c309e926b287fbb32812643d6fc9b1677e026e030876ec68a3b6e714c8c`. The frozen base is `a3342a3e4f415bdecdd76a2ff0a1a4e62521eaea`. These match the supplied freeze. The cited strict-residual and ODE artifacts also match their recorded hashes.

Scope is conditional on the reviewed selected carrier `q_chart=1,n=3,beta=s`, the stated leading forms and degree hypotheses, one fixed `P,Q in I`, and `J(P,Q)=kappa != 0`. This review covers exact system encoding and the ODE's use as a necessary control. It makes no strict-degree exclusion, full-pair existence, source-admission, transfer, or JC2 claim.

## Reconstruction of the identities

With `z=t^(-1)`, `P=t^p A`, `Q=t^q B`, `W=t^w G`, and `p=dh,q=dk`, both `Q^h` and `P^k` have `t`-degree `dhk`. Thus

```text
Q^h-lambda P^k = t^dhk (B^h-lambda A^k) = t^w G
```

is equivalent to `B^h-lambda A^k=z^D G`, where `D=dhk-w=d(h+k)-2`. Consequently the coefficient vanishes for `0<=m<D`, is `G_(m-D)` for `D<=m<=dhk`, and vanishes beyond the available polynomial degrees. The packet's zero padding and index range are correct.

Using `J(F,H)=F_s H_t-F_t H_s`, differentiation gives

```text
J(P,W)=t^(p+w-1) * (A_s*(wG-zG_z)-(pA-zA_z)*G_s).
```

Since `p+w-1=q(h-1)+1`, the identity `J(P,W)=h*kappa*Q^(h-1)` has right side `h*kappa*z*B^(h-1)` after removing the common power. Expanding its coefficient of `z^m` gives exactly

```text
sum_(i+j=m) ((w-j) A_i' G_j - (p-i) A_i G_j')
    = h*kappa [z^(m-1)] B^(h-1).
```

The RHS is zero at `m=0`; every `m>=0` row is included, with all sufficiently high rows zero by finite support. From `m=0`, `w A_0'G_0-p A_0G_0'=0`, equivalent in `C(s)` to `(G_0^p/A_0^w)'=0`.

For `m=1`, set `X=G_1/G_0`, `Y=A_1/A_0`, and `Z=X-(w/p)Y`. Substitution using the order-zero equation gives

```text
p Z' + (A_0'/A_0) Z = -h*kappa*B_0^(h-1)/(A_0*G_0).
```

With `A_0=alpha*r^h`, `B_0=beta*r^k`, and `G_0=c0*r^L*S`, the exponent identity `k(h-1)-h=L` reduces this to the cited `2*S*Z'+S'*Z=eta`, with `eta=-2*kappa*beta^(h-1)/(alpha*c0*d) != 0`. This agrees with the independently reviewed delta-one ODE. The cited ODE result explicitly allows rational `Z`; its survivor `S=s^3(s-1), Z=eta/s^2` is only an ODE solution/control. The packet does not use it as a polynomial pair or as evidence that the full system is soluble.

## Exact membership rows

For `F=sum_(ell=0)^N f_ell(s)t^ell`, the chart substitution is `s=1/u`, `t=u^3 c-u^2=u^2(uc-1)`. Therefore

```text
F(1/u,u^3c-u^2)
 = sum_(ell=0)^N f_ell(1/u) u^(2ell)(uc-1)^ell
 = sum_(j=0)^N H_j(u)c^j,
H_j(u)=sum_(ell=j)^N (-1)^(ell-j) binom(ell,j)
      u^(2ell+j) f_ell(1/u).
```

Because `c` is algebraically independent over `C(u)`, this lies in `C[u,c]` exactly when every `H_j` lies in `C[u]`. The signs, powers, and full row ranges in the packet are correct for `P` and `Q`. Imposing these rows on their same coefficients gives precisely `P,Q in I` under the stated `I=C[t,st,s^2*t,c]` identification. The optional `W` rows are redundant: `W=Q^h-lambda P^k` is determined by the same pair and `I` is a ring. Treating its `g_ell` as separate free coefficients would overstate the system, but the packet expressly forbids that.

## First gap and surviving scope

**FIRST BAD BRIDGE: none in the reviewed encoding.** The exact identities and membership rows are necessary consequences of the hypotheses; the membership expansion is also sufficient for membership. The `J_m` rows are consequences of the single full Jacobian identity, not an independent truncation. The packet's identified next obligation—solve or contradict the coupled system (R), all `J_m`, and all `H^P_j,H^Q_j` for one common `P,Q`—is real and remains open here.

**CONDITIONAL SUFFIX THAT SURVIVES:** Every displayed identity and membership condition is valid under the frozen carrier assumptions. Any finite prefix or ODE survivor alone does not establish a polynomial pair.

**NON-CLAIMS:** No full strict-degree exclusion, exact pair, source admission, `q_chart>1` transfer, target descent, or unrestricted JC2 conclusion.

**REOPENING CONDITION:** A proposed full solution or contradiction must respect all coefficient rows and all exact membership rows simultaneously for the same unchanged `P,Q`; finite-jet or ODE-only evidence is insufficient.
