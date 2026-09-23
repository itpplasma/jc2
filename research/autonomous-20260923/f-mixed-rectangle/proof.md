# A mixed-rectangle polar obstruction on the F surface

23 September 2026. AUTHOR-PROOF pending fresh independent review. Frozen
base `e0a0211c7253999c5506388e1dae6072dd1a9013`. No unrestricted
JC2 conclusion is asserted.

## Contract and closest controls

Work on `B=C[x,v,w]/(x^2w-v(v-1))` with its reviewed nondegenerate
Poisson bracket. Put `z=2v-1`. Let `A in C[x,w]` have
`m=deg_x A>=2` and `n=deg_w A>=2`, and assume its two extreme
coefficients are nonzero constants:

    [x^m]A=alpha in C*,       [w^n]A=beta in C*.           (1)

All interior coefficients `x^i w^j`, `i<m,j<n`, are arbitrary. For
`h in C[z]`, set `F=A(x,w)+h(z)` and `d=deg h`, with `d=-infinity`
when `h=0`.

**Theorem.** If `d<=2n`, `F` has no rational constant-bracket mate by the
reviewed VL-B theorem at its exact hypotheses. If `d>2n` and `d>=m-1`, `F`
has an actual critical point on the surface, so it has no regular
nonzero-constant-bracket mate. Consequently, when `m<=2n+2`, **every**
`h` is excluded from a regular bracket-one pair.

The new implication is the high-`d` statement for arbitrary interior
mixed terms. For example `A=x^6+x^5w+w^2+x`, `h=z^5+z` satisfies (1),
has no retained-line critical point, and attains the boundary
`d=m-1=2n+1`. It is outside the earlier additive-potential theorem,
the D0 balanced-three-layer contract, and VL-B's leading guard in this
high-`d` presentation. The original carrier is this exact surface;
the consumer is its F bracket-one producer. No arbitrary-pair
normalization or plane source adapter is assumed.

## Low-degree transfer

If `d<=2n`, reduce `h(z)` using `z^2=1+4x^2w`. In the unique normal form

    F=sum_(j=0)^n (b_j(x)+c_j(x)v)w^j,

the top `v w^n` coefficient is zero and the top `w^n` coefficient is

    L(x)=beta+4^n h_(2n) x^(2n),                            (2)

where `h_(2n)=0` for `d<2n`. Thus `L(0)=beta!=0`, and every nonzero
root of `L` is simple. Corollary VL-B applies with `M=n,N=2n`; all
lower normal-form coefficients are unrestricted. It excludes a rational
mate, and hence a regular one. No critical-point conclusion is drawn
from this branch.

## The complete high-degree polar curve

Assume `d>2n` and `d>=m-1`. If `F` has a critical point on either retained
line, the claim is done. Otherwise we show that the polar curve forces
one on the `x!=0` chart. Use regular coordinates `(x,z)` there and put
`w=(z^2-1)/(4x^2)`. Differentiating at fixed `z` gives

    F_x=(x A_x-2w A_w)/x,     F_z=h'(z)+z A_w/(2x^2).

Set `D=x A_x-2w A_w`. Condition (1) gives the constant nonzero leading
coefficients

    [x^m]D=m*alpha,          [w^n]D=-2n*beta.             (3)

Thus `x` is integral over `C[w]` and `w` is integral over `C[x]` on
each component of `D=0`. Neither `x` nor `w` is constant on a component:
for fixed `x`, `D` still has degree `n` in `w`, and for fixed `w`, it
still has degree `m` in `x`. Moreover `D(0,w)` is not identically zero,
so no polar component is lost by restricting to `x!=0`.

Take any irreducible component of the polar curve
`C={D=0,z^2=1+4x^2w,x!=0}` and its smooth projective normalization.
At a place where one of `x,w` has a pole, both have poles by the two
integrality statements. Write `p=-ord(x)>0`, `r=-ord(w)>0`; then `z`
has a pole of order `q=p+r/2>0`. Conversely, places with finite `x,w`
have finite `z`. Every polar component has an infinite place because
`x` is nonconstant on it. At an infinite place, each monomial
`a_(ij)x^i w^j` of `A` with `j>=1` contributes to the second term of
`F_z` with pole order at most

    q+i*p+(j-1)*r-2*p = (i-1)*p+(j-1/2)*r.             (4)

Here `i<=m-1`, since the sole `x^m` term has constant coefficient and
vanishes under `A_w`; also `j<=n`. By `d>=m-1` and `d>2n`, the pole
order `(d-1)q` of `h'(z)` exceeds (4) by

    (d-i)*p+(d-2j)*r/2 > 0.                              (5)

Cancellation is impossible, so `F_z` has a pole at every infinite
place, on every component.

It remains to check the finite points omitted by `x!=0`. Integrality
makes `w` finite when `x=0`; the surface equation makes `z=±1`.
Let the limiting `w` be `w0`, and put `p=ord(x)>0`. Since `D=0`,
`w0 A_w(0,w0)=0`. At either retained point, `x,w` are local surface
coordinates and `dz=0`; therefore if `A_x(0,w0)=A_w(0,w0)=0`, the
already-allowed boundary critical point exists. In the remaining cases:

* If `w0!=0`, then `A_w(0,w0)=0` and `A_x(0,w0)!=0`. On the polar,
  `A_w=x A_x/(2w)`, so `z A_w/(2x^2)=z A_x/(4xw)` has order `-p`.
* If `w0=0` and `A_w(0,0)!=0`, the second term of `F_z` has order
  `-2p`.
* If `w0=0`, `A_w(0,0)=0`, and `A_x(0,0)!=0`, `w` is nonzero as a
  rational function on the component because `D(x,0)=x A_x(x,0)` is
  not identically zero. With `s=ord(w)>0`, the same identity
  `z A_w/(2x^2)=z A_x/(4xw)` has order `-(p+s)`.

In every case `h'(z)` is regular, so every finite omitted point is a
pole of `F_z`, unless a boundary critical point has already proved the
claim. A nonconstant rational function with a pole on a complete
normalized curve has a zero. Every omitted place is a pole, so such a
zero lies in the actual `x!=0` polar chart. There `F_x=F_z=0` in
regular surface coordinates. Thus `F` has a critical point and cannot
have a regular constant-bracket mate.

## Hostile control and boundary

The two constant-extreme conditions cannot simply be replaced by a
boundary noncriticality assumption. Put

    A=x+x^5w^2,
    f(z)=1+(z^2-1)^2/16,
    h(z)=17z^3/48-z^5/40+z^7/112.

On `x!=0`, this gives `F=x f(z)+h(z)` and `h'(z)=z^2 f(z)`.
The polynomial `f` is squarefree: `f'=z(z^2-1)/4`, while
`f(0)=17/16` and `f(±1)=1`. Thus
`F_x=f=0` implies `F_z=x f'!=0`. At `x=0`, `dF=dx`. Hence this is an
exact critical-free output with `deg h=7>max(5,4)` and boundary
transversality. It violates (1): its extreme coefficients are `w^2`
and `x^5`. Its retained-line restrictions are constant, so the reviewed
boundary theorem already excludes it from a bracket-one pair. This is a
falsifier of the weaker polar claim, not a JC counterexample.

The actual F endpoint `x^2w=v(v-a)`, `a!=0`, rescales to this surface
by `V=v/a,W=w/a^2`; the form and conditions (1) are preserved.
The proof uses the two-dimensional surface relation and complete polar
curves, so it does not imply invertibility of the three-dimensional
Keller control. For `m>2n+2`, the middle range `2n<d<m-1` is not covered
here. Genuinely mixed outputs without the constant extreme coefficients
also remain open.
