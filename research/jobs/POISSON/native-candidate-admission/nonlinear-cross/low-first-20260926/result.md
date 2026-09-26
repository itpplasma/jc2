# Nonlinear shared-profile test: exact critical-point rejection

**Scope.** This is a scoped rejection of one genuinely mixed native test
family. It is not an admission result and says nothing about other profiles.

## Exact native form and decoder

Use

```text
B2 = C[q,w,r]/(q^2*r-T),  T=w(w-1),
{q,w}=q^2, {q,r}=2w-1, {w,r}=2qr.
```

Test the shared nonlinear profile

```text
F = w + q^(-1)*T + q^(-2)*T^2
  = w + q*r + q^2*r^2.                         (1)
```

Its Laurent weights are `-2,-1,0`, with the required coefficient
divisibilities `T^2 | T^2` and `T | T`; it is a native polynomial. The
cross terms share `T`, so this is not a coefficient change in the earlier
three-positive-layer profile.

The whole-plane decoder is

```text
D=1+x^2*y,  q=x*D,  w=D^2,  r=2*y+x^2*y^2.
```

It obeys `q^2*r=w(w-1)` and `J(q,w)=2*q^2`. The decoded polynomial is

```text
P=F o phi = D^2 + x*D*(2*y+x^2*y^2)
                 + x^2*D^2*(2*y+x^2*y^2)^2.    (2)
```

## Exact discriminator

On `q != 0`, `(q,w)` are local coordinates and

```text
F_q = -2*T^2/q^3 - T/q^2,
F_w = 1 + 2*T*T'/q^2 + T'/q,   T'=2*w-1.
```

At `(q,w) = (-1,1)`, `T=0`, `T'=1`, so both derivatives vanish. This point
lies on the native surface with `r=T/q^2=0`. It lifts to the decoder point
`(x,y)=(-1,0)`: there `D=1`, `(q,w,r)=(-1,1,0)`, and `J(q,w)=2 != 0`.
Thus `dP(-1,0)=0`, which makes `J(P,Q)(-1,0)=0` for every polynomial mate
`Q`. Formula (1) cannot be a decoded constant-Jacobian candidate with
nonzero Jacobian.

There is a second witness at `(q,w,r)=(1,0,0)`, but it is unnecessary; the
`w=1` witness already lies in the decoder image. The exclusion is exact and
unbounded in mate degree. It does not establish a general critical-point
theorem for nonlinear cross-coupled families.

## Reproducibility

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

SHA-256 inputs:

```text
d64513e2d1924ac4d82db9a113d723f48f37c43f656abc6b6485c2b77fb2ae7e  research/lane-depth/POISSON/native-candidate-admission/three-way-mixing/result.md
8f8c4b519cb0b5351f691c7222a7a8fbddfdecaa24981083a7ec9872af543030  docs/queue/poisson.yaml
```
