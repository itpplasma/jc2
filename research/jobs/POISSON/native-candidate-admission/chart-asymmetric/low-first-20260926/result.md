# An asymmetric sparse B2 profile surviving the recorded chart moves

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Ansatz and ring membership

Work in `B2=C[q,w,r]/(q^2 r-w(w-1))`, with the recorded bracket and whole-plane decoder

```text
q=xD, w=D^2, r=2y+x^2*y^2, D=1+x^2*y.
```
For complex parameters `lambda,a,b,c,d,u,v` satisfying
`lambda*a*c != 0` and `u != v`, set

```text
K(w)=a(w-u)^2+b,  L(w)=c(w-v)^2+d,
F=lambda*r*w^2 + q*K(w) + q^3*L(w).
```
Its Laurent weights are exactly `-2,+1,+3`; in the localization its bottom layer is
`q^(-2)H(w)`, where `H=lambda*w^3(w-1)`. The bottom is a literal native polynomial:
`q^(-2)H=lambda*r*w^2`. Thus the negative chart term is not an unrecorded affine
pole. The normalized decoded polynomial is explicitly

```text
(F o phi_2)/2 = 1/2 * [lambda*(2*y+x^2*y^2)*D^4
                         + x*D*K(D^2) + x^3*D^3*L(D^2)],
```
which is polynomial on all of `A2`.

## Exact sparse-orbit invariant

For a recorded shear, write `s=q^2 h(q)` and
`h=h0+h1*q+h2*q^2+h3*q^3+...`. Taylor expansion gives the coefficients at
weights `0,1,2,3` of the sheared F:

```text
0: H' h0
1: K + H' h1
2: H' h2 + H'' h0^2/2
3: L + H' h3 + H'' h0*h1 + K' h0.
```
Here primes mean `w` derivatives. Since `H'` is a nonzero cubic, preserving the
sparse support `{-2,+1,+3}` first forces `h0=0` from weight 0, then `h2=0`
from weight 2. The weight-1 profile is `K+H'h1`; since `K` is exactly quadratic
and `H'` has degree three, preserving an exactly quadratic weight-1 profile
forces `h1=0`. With `h0=h1=0`, weight 3 is `L+H'h3`; preserving its exact
quadratic degree forces `h3=0`. Consequently both quadratic profiles, hence
both centers `u,v`, are unchanged by every recorded shear that takes this
ansatz back into the same sparse quadratic-profile class.

The recorded reflection `(q,w,r)->(-q,1-w,r)` sends the centers to
`(1-u,1-v)` (and changes signs of the odd-weight coefficients). Therefore the
unordered separation invariant `(u-v)^2` is unchanged by reflection and by
compositions of the recorded shears and reflection, whenever the result lies
in this sparse class. Since `u!=v`, this asymmetry cannot be removed by those
moves. This is a scoped orbit statement, not a classification of `Aut(B2)`.

## Scope

This gives a genuinely distinct, whole-plane-polynomial mixed ansatz and an
exact discriminator against the recorded chart moves. It does not solve
`{F,G}=constant`, establish a mate, or prove the profile survives arbitrary
native automorphisms. The next falsifier is the complete Laurent coefficient
system for a mate in this `-2,+1,+3` family, followed by a whole-plane critical
point check before any search for a decoder mate.

## Frozen input hashes

```text
research/lane-depth/POISSON/native-candidate-admission/three-way-mixing/result.md
  d64513e2d1924ac4d82db9a113d723f48f37c43f656abc6b6485c2b77fb2ae7e
docs/queue/poisson.yaml
  8f8c4b519cb0b5351f691c7222a7a8fbddfdecaa24981083a7ec9872af543030
```
