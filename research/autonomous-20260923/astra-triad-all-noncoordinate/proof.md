# A rational submersion with no affine-line fibre component

23 September 2026. Owner: `astra_triad_all_noncoordinate`.
Base: `a0d4b370926efe5e652fc66da93cada64ff6cd0f`.
**AUTHOR-PROOF of the precise countercontrol below. The nonsingular
all-noncoordinate triad implication remains OPEN. No review or promotion
is claimed.**

## The exact attack and its first failed bridge

The assigned original-plane problem is to exclude polynomials `u,A,B` in
`S=C[x,y]` with

```
W=B-A,       ABW != 0,       (A,B)=S,       (u_x,u_y)=S,
B Jac(u,A)-A Jac(u,B)=ABW,
C(u,B/W)=C(x,y).
```

The three-coordinate cases and the marked-component unit obstruction
are already independently reviewed. This attack tests a global proposed
producer: a rational polynomial submersion on the original plane should
have an affine-line component in some fibre. Such a component would
indeed contradict the triad, including when the component is outside
`ABW=0`. But the producer is false, even with a polynomial birational
partner. The countercontrol is explicit and its every fibre is determined
below.

The valid consumer is the actual R4 `mu=11,r=4` reduction in
`../campaign-r4-f2-highr/proof.md`: an independently proved complete
triad obstruction would exclude that carrier. Neither its existence
nor the R4 marked passport is assumed in the countercontrol.

The new information beyond the earlier sole-`C*` contraction control is
the absence of an affine line in **every** fibre of the submersion. The
earlier example `x(xy-1)` has the line `x=0` in its zero fibre and does
not decide this proposed producer. The new control does not have three
split punctures, so it does not refute the precise triad implication.

## An affine-line component really would be decisive

Put `D_u=Jac(u,-)` and `E=V(ABW)`. Comaximality and the identity give

```
D_u(A)=Aa,   D_u(B)=Bb,   a-b=W,   D_u(W)=W(b-A)
```

with polynomial cofactors. Every component of `E` is therefore vertical
for `u`: the induced nonzero derivation on its one-variable function
field annihilates `u`, forcing `u` to be constant. The submersion makes
each `u`-fibre smooth and its components disjoint. The reviewed unit
obstruction proves that no component of `E` is an affine line.

Suppose a different component `T` of a fibre `u=c` were an affine line.
It is disjoint from `E`. The morphism

```
t=[B:W]: A2 -> P1
```

restricts on `T` to a regular function omitting `0,1,infinity`.
Omitting zero and infinity already makes it a unit in `C[T]=C[s]`, hence
constant. On the other hand

```
Jac(u,t)=AB/W
```

is nonzero along `T`. Since `du` is nonzero there, `dt` cannot vanish
on its tangent direction. This is a contradiction. Consequently a
triad has no affine-line component in any `u`-fibre, not merely in its
three marked divisors. This observation does not produce such a component.

The marked-component part reuses the exact scope of
`../../autonomous-20260922/darboux-triad/contraction-countercontrol-max.md`
and its
`review-contraction-astra/review.md`. The full source adapter and its
review are in `../../autonomous-20260922/two-polar-source-sections/`.

## The original-plane countercontrol

Use source coordinates `x,y` and define

```
z = xy,
d = 1-x^2+x^3 y = 1+x^2(z-1),
h = x(z-1)^2+y,
v = xh,
u = dh.
```

Thus, explicitly,

```
u=x^6 y^3-3x^5 y^2+3x^4 y+2x^3 y^2-x^3-3x^2 y+x+y.
```

The map `(v,u)` is the published birational example in Shpilrain--Yu,
*Birational morphisms of the plane*, arXiv:math/0309125v1, Example 1,
PDF page 5. The displayed example and its construction were read in the
[primary manuscript](https://arxiv.org/pdf/math/0309125). Its use here as
a rational submersion with the complete fibre census is established
directly below; no assertion of historical novelty is made.

Direct identities give

```
Jac(v,u)=u,
xh-(z-1)d=1.
```

In particular `(d,h)=S`. The inverse field coordinates are as follows.
Use `V,U` for target values of `v,u` and put

```
K(V,U)=U^2-V^2(V-1),
x=VU/K,
y=K[U^2-V(V-1)^2]/U^3.                         (I)
```

Both rational compositions are the identity, so
`C(u,v)=C(x,y)`. A useful exact identity is

```
K(v,u)=d h^2.
```

All these equations hold in characteristic zero. They can be verified
by substitution without a search, numerical approximation, or degree
cutoff.

## The zero fibre and nonsingularity

The zero fibre of `u` is the disjoint union `E_d union E_h`, where
`E_d={d=0}` and `E_h={h=0}`. The unit identity above makes them disjoint.

On `E_d` one has `x!=0`, and

```
y=(x^2-1)/x^3.
```

This identifies `E_d` with `Gm`. It is smooth; directly `d_y=x^3` is
nonzero there.

On `E_h`, the function `d` is a unit. Set `r=x/d`. The identities
`xh=0` and `xh-(z-1)d=1` give

```
d=1/(1+r^2),   x=r/(1+r^2),   y=-r(1+r^2).       (II)
```

Conversely (II), for any `r` with `1+r^2!=0`, satisfies `h=0`, and
`x/d=r`. These are inverse morphisms. Hence

```
E_h ≅ A1_r minus {i,-i}.
```

In particular this curve is smooth, irreducible, and has three
punctures in its smooth projective completion. Neither zero-fibre
component is an affine line.

If `du` vanished at a point, `Jac(v,u)=u` would force that point onto
the zero fibre. Along `E_d`, the equality `du=h dd` has a nonzero unit
coefficient and `dd!=0`. Along `E_h`, similarly `du=d dh` and `dh!=0`.
Thus `du` vanishes nowhere on the entire original plane. A separate
exact Groebner computation of `(u_x,u_y)` gives `[1]`; this is an
independent algebraic check of the geometric submersion proof.

## All nonzero fibres

Fix `c!=0`. On `u=c`, both `d` and `h` are units, and
`K(v,c)=dh^2!=0`. Formula (I) is regular for `U=c` and `K(V,c)!=0`.
The two compositions therefore give an isomorphism, not just a
birational parametrization:

```
{u=c} ≅ A1_V minus {V : c^2-V^2(V-1)=0}.          (III)
```

The cubic on the right has three distinct roots except when
`c^2=-4/27`. Its derivative is `-V(3V-2)`. Since `c!=0`, a multiple
root can only be `V=2/3`; at the exceptional two values of `c`, it is
double and the other root is `V=-1/3`. There is no triple-root case.
Consequently every nonzero fibre is irreducible and is an affine line
minus either two or three distinct points. None is an affine line.

Together with the zero-fibre calculation, this proves:

> A polynomial on the original complex affine plane can be a
> submersion, have rational generic fibre, and have a polynomial
> birational partner, while no component of any fibre is an affine line.

The implication from those three hypotheses to an affine-line fibre
component is therefore refuted at every-degree scope by one exact
polynomial control. It cannot be used as the missing triad producer.

## Exactly why this is not a triad counterexample

Over `k=C(U)`, the generic `u`-fibre has coordinate ring

```
k[V,1/(U^2-V^2(V-1))].
```

Its punctures on `P1_k` are infinity and the degree-three closed point
defined by `K(V,U)`. The latter is irreducible: `V^2(V-1)` is not a
square in `C(V)`, so `U^2-V^2(V-1)` is irreducible in `C[V,U]`; Gauss's
lemma then gives irreducibility over `C(U)` as a polynomial in `V`.
It is primitive in that polynomial presentation. Thus infinity is the
only `k`-rational puncture.

An exact triad would produce three distinct `k`-rational punctures,
the zero, one-point, and pole of its birational coordinate `t`.
Indeed their inverse images in the source are vertical divisors, so
none is a point of the generic affine fibre. Any other birational
generic-fibre coordinate is a Mobius transform of `V` over `k`; the
number of degree-one punctures is unchanged. Therefore **this very
polynomial `u` cannot support an exact triad**. Its nonsingularity is
not a falsifier of the assigned exact implication.

The first remaining bridge is now explicit: one needs a global
affine-line-component theorem that uses the three split marked
punctures and the exact unit-ideal Hamiltonian identity, or another
global argument from those hypotheses. Rationality, nonsingularity,
polynomial field generation, and the original plane are insufficient.
The complete missing-divisor balance and local primitive-unit theorem
remain valid conditional inputs; neither supplies the missing global
incidence restriction.

This does not exclude R4 `r=4`, prove a new chart admission, produce a
Keller mate, or prove unrestricted JC2. The argument is specific to
curve fibres and two birational coordinates on a surface; it makes no
dimension-free inference from a nonsingular differential. No status
file, formal file, index, commit, or push was changed by this worker.

## Reproducibility and review boundary

`check.py` performs exact rational arithmetic over `Q`, verifies both
inverse compositions, checks the two zero-fibre parametrizations, and
computes the gradient ideal independently of the fibre proof. It also
checks that replacing `u` by `u^2` fails the submersion test. Its input
and output are frozen with this proof in `freeze.json` and
`candidate.patch`. The script does not establish the open triad theorem.

The unchanged reviewed dependencies are the source adapter, marked
unit obstruction, and primitive-unit theorem. Their digests are
recorded in the freeze file. Independent review of this new scoped
countercontrol must come from a fresh reviewer.
