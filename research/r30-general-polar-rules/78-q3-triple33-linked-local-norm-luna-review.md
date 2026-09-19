# Luna Max review — q=3 `[3,3]` linked-band local norm

19 September 2026. **PASS WITH SCOPE.** This is an independent review of
`76-q3-triple33-linked-local-norm.md` and its checker. The finite-local norm
normalization, generic and rank-drop scalings, explicit controls, and scope
boundaries pass. The result is a packet-local linked-band control; it does
not establish a source-faithful R27 q=3 submersion obstruction or a Keller
bridge. No PLAN or proof-graph edit was made.

## Frozen inputs and hashes

The current review base is

```text
c6fe97d9bfccad4f99d0d52d00af15e44bb7f253
```

The exact current SHA-256 hashes are

```text
8ebad8804c34f000d3add132d1517f808667eb3ac6fd2ae20eea06ed02bfbe45  76-q3-triple33-linked-local-norm.md
f45989ec60de0366f071a6cef9ff8a8bcdb02464753a939cd67a69472e18716e  check_q3_triple33_linked_local_norm.py
cac7bfceed54785d8ea55622d0e26be26ec0276e8aad9b031bc54735e6d98484  60-q3-prefix-retaining-uniform-primary-candidate.md
```

The first two are uncommitted review inputs, identified by their exact bytes.

## Linked family and quotient audit

I independently reconstructed the specialized bands from note 60:

```text
A=z^3*(z-1)^3,
B=b0+b1*z+b2*z^2+(6*beta-2*delta)*z^3-2*beta*z^4,
C=c0+c1*z+c2*z^2-2*(3+gamma)*z^3+6*z^4-2*z^5.
```

Solving the literal packet-local equations `B(0)=B(1)=0` gives
`b0=0` and `b1=-b2-4*beta+2*delta`, exactly as stated. Direct
differentiation then gives

```text
r0=B'(0)=-b2-4*beta+2*delta,
r1=B'(1)= b2+6*beta-4*delta,
C(0)=c0,
C(1)=c0+c1+c2-2*gamma-2.
```

The quotient is correctly labeled packet-local: it is the vanishing of the
first `s` coefficient `3*B(alpha)` in `G=4*A+3*s*B+2*s^2*C+s^3*D`, not a
source/Keller consequence.

## Independent finite-local norm audit

At a separated triple root `alpha`, write `z=alpha+x` and
`A(alpha+x)=a*x^3+O(x^4)`, with `a=-1` at 0 and `a=1` at 1. The local
factor of `F=Psi_z` has degree two because the coefficient `3*a` of `x^2`
is a unit. This is the finite local algebra used below; no raw global
resultant is substituted for it.

### Generic derivative branch

For `r=B'(alpha)!=0`, the independent substitution `s=t^2`, `x=t*X`
gives

```text
F/t^2 = 3*a*X^2+r+O(t),
G/t^3 = 4*a*X^3+3*r*X+O(t).
```

The exact resultant of the two leading rows is

```text
Res_X(3*a*X^2+r,4*a*X^3+3*r*X)=25*a^2*r^3.
```

The product over the two local roots is the resultant divided by the leading
coefficient of the first row raised to the degree of the second row,
`(3*a)^3`. Hence the local norm coefficient is

```text
25*r^3/(27*a).
```

This is the correct normalization: the denominator is the fixed unit from
the quadratic row, not a parameter such as `r`. Therefore

```text
N0(s)=-25*r0^3/27*s^3+O(s^4),
N1(s)= 25*r1^3/27*s^3+O(s^4).
```

An independent symbolic replay of both rows and resultants agrees exactly.

### Rank-drop branch

If `r=0`, the scaling `s=q`, `x=q*Y` gives, after imposing the rank
equation before dividing by `q^2`,

```text
F/q^2=3*a*Y^2+B''(alpha)*Y+C'(alpha)+O(q),
G/q^2=2*C(alpha)+O(q).
```

The second leading row is constant, so its norm in the rank-two local algebra
is directly `(2*C(alpha))^2`; equivalently its resultant with the quadratic
row is `4*C(alpha)^2`. Thus

```text
N_alpha(s)=4*C(alpha)^2*s^4+O(s^5).
```

This remains valid when the leading quadratic has a repeated root, since the
norm counts the rank-two algebra with multiplicity. If `C(alpha)=0`, the
coefficient vanishes and the higher-contact zero stratum is retained; no
emptiness conclusion is taken. The rank equations and residuals replay as

```text
r0=0: b2=-4*beta+2*delta, r1=2*(beta-delta), C(0)=c0;
r1=0: b2=-6*beta+4*delta, r0=2*(beta-delta), C(1)=C1.
```

Both equations give `r0=r1=0` exactly when `beta=delta,b2=-2*beta`, with
`B=-2*beta*z^2*(z-1)^2`; the note correctly leaves this double-drop stratum
for higher local terms.

## Controls and scope

The checker replay passes:

```text
python3 research/r30-general-polar-rules/check_q3_triple33_linked_local_norm.py
PASS q=3 [3,3] linked native local norm control
r0, r1: (-b2 - 4*beta + 2*delta, b2 + 6*beta - 4*delta)
generic norm coefficients: -25*r0^3/27, 25*r1^3/27
rank-drop norm coefficient: 4*C(alpha)^2
source/Keller adapter and U4 closure: OPEN
```

The displayed positive-dimensional survivor is genuine at the packet level:
`beta=gamma=delta=0`, `b0=0`, `b1=-r`, `b2=r`, `r!=0`, `d0!=r`, with
`c0,c1,c2` free gives `lambda=d0-r!=0` and both nonzero order-three norms.
The zero/rank control with `B=0`, `c0=1`, `d0=1` gives `lambda=1` and
order-four leading norms at both roots. The one-branch controls have the
stated `lambda=-3` and `lambda=-1` values and the stated order-three/order-
four split. These are legal only in the note's packet-local sense; they are
not source-faithful Keller survivors.

## Verdict and first unsupported implication

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact linked-band coefficient image; packet-local quotient
  B(0)=B(1)=0; finite-local norm normalization; generic and rank-drop rows;
  explicit positive-dimensional, zero, and one-branch controls.
FIRST UNSUPPORTED IMPLICATION: identifying this normalized coefficient image,
  quotient, and lambda condition with the actual earlier-contact quotient or
  submersion coupling of every q=3 RNS/Keller source, or using the survivors
  to close the U4/source adapter. The source/mate bridge and any 24-budget
  implication remain OPEN.
CONDITIONAL SUFFIX: the exact local-norm identities can be reused as a
  packet-local compatibility control and as a warning against generic-rank
  or raw-global-resultant obstructions.
NON-CLAIMS: no global polar exclusion, no [3,2,1] result, no root-collision
  result, no polynomial mate, no Keller theorem, and no JC2 conclusion.
```
