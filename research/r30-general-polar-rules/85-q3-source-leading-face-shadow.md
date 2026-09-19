# q=3 source-leading-face bridge: full-row shadows and degree-drop boundary

19 September 2026. **DISCOVER / EXACT-COMPUTATION-SCOPED.** This note is a
source-shaped obstruction to a bounded source/mate adapter. It does not edit
`PLAN.md` or the proof graph, and none of the displayed pairs is a legal
Keller source. Companion checker:
`check_q3_source_leading_face_shadow.py`.

## Frontier packet

The desired source-faithful implication is

```text
literal q=3, ell=0, r=2 RNS source with J(P,Q)=1
  => wt_T(P)>=-8, wt_T(Q)>=-4s, beta!=0,
     and a finite nonzero P-face root,
```

where the nominal rectangles are `[0,4] x [0,6]` and `[0,2s] x [0,3s]`,
`wt_T(x^i y^j)=i-2j`, and `beta` is the Q northeast coefficient. Note 80
shows that the first coupled lower-y row alone leaves a below-face freedom;
note 79 gives the opposite-face coupling only after `beta!=0` and the actual
Q scale are supplied. The question here is whether the remaining
inhomogeneous Jacobian rows already provide the missing source bridge.

## An exact full-row shadow family

Put

```text
z=x^2*y,       H=y^2*(z-1),       F(z)=z^2*(z-1),
P=H^2+x,
c_j=(-1)^j*binomial(3*j+1,j),  M_j=4*j+2,
s_j=9*j+5.
```

For `j>=0`, define the native polynomial

```text
T_j(P,H) = c_j * sum_(ell=0)^M_j
    (-1)^ell*binomial(M_j,ell)
    P^(M_j-ell)*H^(j+2*ell+1)/(j+2*ell+1),
Q_N=sum_(j=0)^N T_j(P,H).
```

Direct differentiation gives the exact identity

```text
J(P,Q_N)=F'(z)*sum_(j=0)^N c_j*F(z)^j.                 (1)
```

The coefficients are the Taylor coefficients of the local inverse derivative
at `z=1`, so

```text
J(P,Q_N)-1 is divisible by (z-1)^(N+1),
[ (z-1)^(N+1) ](J(P,Q_N)-1)=-c_(N+1).                 (2)
```

This is the complete inhomogeneous native Jacobian equation through an
arbitrarily prescribed finite terminal depth, not only its homogeneous face
part. In the exact terminal chart

```text
x=t*Z,  y=t^(-2)/Z,  Z=1+t^4*W,
```

the transformed defect is

```text
J_(t,W)(P,Q_N)-t^2/Z = O(t^(4*N+6)),
```

with a nonzero first coefficient. Thus no fixed finite collection of native
inhomogeneous rows can force the desired source implication uniformly in the
mate degree.

## Support, weights, and finite face roots

Every `T_j` lies in `[0,2s_j] x [0,3s_j]`, and `Q_N` lies in
`[0,2s_N] x [0,3s_N]` with a nonzero northeast coefficient. For even `N`,
`s_N=9N+5` is odd and `gcd(2,s_N)=1`, so these are source-shaped odd-scale
controls at the actual scale. The exact leading faces are

```text
P_face = (Z-1)^2/Z^4,
Q_face = beta_N*(Z-1)^(s_N)/Z^(2*s_N),  beta_N!=0,
```

so `wt_T(P)=-8`, `wt_T(Q_N)=-4s_N`, and both have the finite nonzero face
root `Z=1`. The checker replays `N=0` (`s=5`) and `N=2` (`s=23`), with
`N=4` (`s=41`), with transformed defect orders `6`, `14`, and `22`.

The family therefore does not refute the weight inequalities or the finite
root conclusion. It does refute their derivation from any bounded number of
full native rows. The source itself has affine critical points, so it is not a
Keller source; (1)--(2) are a finite-depth shadow, not a completed pair.

## Explicit beta=0 / degree-drop stratum

Embed `Q_0` (actual scale `s=5`) in the larger nominal rectangle with
`S=7`. Its coefficient of `x^(2S)y^(3S)` is exactly zero, hence the nominal
`beta` is zero, while its actual lower Q corner at scale five is nonzero and
the same finite-depth Jacobian shadow remains. The nominal scale is still odd
and coprime to two, but note 79 cannot be applied with `m=S`: the first
opposite-chart band has dropped degree. A legal source proof must either
exclude this branch or restart the opposite-face calculation at the actual
nonzero band. If the entire nominal band vanishes, even that actual-scale
identification is an additional hypothesis.

This is an exact degree-drop control, not a legal Keller falsifier. It prevents
silently replacing `beta=0` by `beta!=0` in the odd-scale coupling.

## Lower-prefix stratum

The nonconstant-prefix P-only control

```text
K=H+y+x*y,       P_ctrl=K^2+K+x
```

lies in the same `[0,4] x [0,6]` rectangle, has northeast coefficient one,
and has the exact chart identity

```text
t^4 K=(Z-1)/Z^2+t^2/Z+t^3.
```

The selected face prefix begins `Z=1-t^2-t^3+O(t^4)`. An exact Groebner
certificate shows that `(P_ctrl,x,P_ctrl,y)` has a proper zero-dimensional
critical ideal, so no polynomial Q can turn this P into a Keller pair. The
control records that a finite face root and a nonconstant lower prefix are
compatible with native support and polynomiality; the full source/mate
equations must still decide the stratum. It does not justify a Laurent
recentring or a constant-prefix assumption.

## Relation to the first lower-y row

For completeness, at `s=5`, `b=x^2`, and

```text
P=b^2*y^6+p_1*y^5+lower,
Q=beta*b^s*y^(3s)+q_1*y^(3s-1)+lower,
```

the exact coefficient identity remains

```text
[y^(3s+4)]J=-b*(3b*d_1'-(3s-1)b'*d_1),
d_1=2q_1-beta*s*b^(s-2)*p_1.
```

Taking `p_1=1` and `q_1=(s/2)beta*x^(2s-4)` kills this complete row while
giving weights `-10` and `-4s-2`. Later rows and the constant equation may
remove this freedom; the checker labels it as a first-row control only.

## Result and source boundary

The exact evidence gives a bounded hard stop, not a legal counterexample:

```text
RESULT: full inhomogeneous native rows admit arbitrarily deep
        source-shaped shadows; beta=0 and nonconstant-prefix strata cannot
        be silently discarded.
FIRST OPEN IMPLICATION: the complete polynomial equation J(P,Q)=1 together
  with the actual RNS passport/source and mate degree must force the two
  leading-weight inequalities, a nonzero actual Q northeast band, a finite
  nonzero P-face root, and the required prefix behavior.
SURVIVING CONDITIONAL SUFFIX: once beta!=0, the actual scale is fixed, and the
  leading P/Q faces have the stated finite-root hypotheses, note 79's odd-scale
  opposite-face coupling applies; this note does not supply those hypotheses.
NON-CLAIMS: no full Keller pair, no source-to-chart theorem, no parity
  conclusion for a degree-drop scale, no lower-prefix closure, and no JC2
  conclusion.
```

Reproduce with:

```text
python3 research/r30-general-polar-rules/check_q3_source_leading_face_shadow.py
```
