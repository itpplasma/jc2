# Decoder and native membership precheck for the asymmetric q³ profile

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Native membership

In `B2=C[q,w,r]/(q²r-w(w-1))`, let

```text
T=w(w-1), K=a(w-u)²+b, L=c(w-v)²+d,
F=lambda*r*w² + q*K + q³*L.
```

The Laurent form is `q⁻² H+qK+q³L` with `H=lambda*w³(w-1)=lambda*T*w²`. The native normal-form condition for a coefficient at weight `j` is
`T^max(0,ceil(-j/2)) | g_j(w)`. At `j=-2`, this requires `T|H`, which holds exactly by the displayed factorization; at weights `1,3` there is no condition. Thus `F` is an exact native polynomial for all parameters. Under `lambda*a*c!=0` and `u!=v`, its three displayed weights are nonzero and distinct; this does not assert a mate.

## Whole-plane decoder

Set `D=1+x²y` and

```text
q=xD,  w=D²,  r=2y+x²y².
```

Then `q²r=w(w-1)` identically. The normalized decoded polynomial is

```text
P=(F o phi₂)/2
 = 1/2 * [lambda*(2y+x²y²)*D⁴
          + x*D*(a*(D²-u)²+b)
          + x³*D³*(c*(D²-v)²+d)].
```

This is polynomial on all of `A²`, with no canceled or assumed denominator. Direct differentiation gives the generator identities

```text
J(q,w)=2q²,  J(q,r)=2(2w-1),  J(w,r)=4qr.
```

They agree with twice the defining Poisson brackets. By the chain rule and the derivation rule, for every `f,g in B2`,
`J(f o phi₂,g o phi₂)=2*{f,g} o phi₂`. In particular, if an exact native bracket equation is later established, its decoded Jacobian transfer uses this factor; this precheck establishes no such equation or mate.

## Image and exceptional loci

For `q!=0,w!=0`, choose either square root `delta²=w` and set
`x=q/delta`, `y=(delta-1)*delta²/q²`. Then `D=delta`, and the decoder gives `(q,w,r)` with `r=T/q²`. Thus it covers this open part of the surface. Its image is not the whole surface: `w=D²=0` forces `D=0` and hence `q=xD=0`, so every point with `w=0,q!=0` is omitted. On the remaining `q=0` fibers, `w=1` is covered by `x=0` with arbitrary `r=2y`; for `w=0`, `D=0` gives `r=2y+x²y²=y`, with `x²y=-1`, so precisely `r!=0` occurs. The point `(q,w,r)=(0,0,0)` is omitted as well. These image omissions prevent treating `phi₂` as surjective; the polynomial identity and chain-rule transfer hold globally regardless.

The decoder determinant `J(q,w)=2q²` vanishes along `q=0`, so the generic inverse formula is not an etale-coordinate argument there. No claim about surjectivity or exceptional-locus coverage is used to infer a mate or noninvertibility result.

## Frozen inputs

```text
research/lane-depth/POISSON/native-candidate-admission/three-way-mixing/result.md
  d64513e2d1924ac4d82db9a113d723f48f37c43f656abc6b6485c2b77fb2ae7e
research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/result.md
  7f013de1659f61a926e85f29a8a270c019c1305baa1cba5c2a2f01e0f7d81c21
docs/queue/poisson.yaml
  8f8c4b519cb0b5351f691c7222a7a8fbddfdecaa24981083a7ec9872af543030
```
