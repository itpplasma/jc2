# Additive-potential outputs on the retained-line surface

23 September 2026. AUTHOR-PROOF pending independent review. Base
`820fd148`. This is a scoped obstruction on the F surface, not an
unrestricted JC2 proof.

## Contract and existing inputs

Let `B=C[x,v,w]/(x^2w-v(v-1))`, put `z=2v-1`, and give `B` its reviewed
nondegenerate Poisson bracket. For arbitrary polynomials
`phi in C[w]`, `f in C[x]`, and `h in C[z]`, set

    F=phi(w)+f(x)+h(z).                                      (1)

**Theorem.** No `G in B` satisfies `{F,G} in C*`. When `deg phi>=2`, this
excludes every degree and coefficient profile in the additive-potential
class, including the earlier three-weight family. If `deg phi<=1`, the
reviewed retained-line theorem already excludes `F` as a component of a
bracket-one pair. No arbitrary output is claimed to admit form (1).

The original carrier is the exact smooth surface above. The consumer is the
F bracket-one producer; no source-plane realization or target normalization
is used. The new step is the full polar-curve critical-point proof in the
high-`z`-degree range. The low-degree range invokes the independently
reviewed variable-leading theorem at its literal hypotheses. The
positive-weight-one case invokes D0's independently reviewed P1 lemma.
The closest control is D0's balanced three-layer theorem, which leaves
one negative and multiple positive layers open; the earlier three-weight
packet is a strict subfamily of (1).

## Elementary cases and the low-`z`-degree transfer

Assume `n=deg phi>=2`. If `f'(0)=0`, choose a root `w0` of `phi'` and the
retained point `(x,v,w)=(0,0,w0)`. The surface is smooth there and `x,w`
are local coordinates; `dv=0` at that point. Thus
`dF=f'(0)dx+phi'(w0)dw+2h'(-1)dv=0`, so `F` has an actual critical point.

Suppose `f'(0)!=0`. If `deg f=1`, the highest positive weight of `F` is
exactly one for `wt(x,v,w)=(1,0,-2)`, while `phi` supplies a negative
weight. Reviewed D0 Lemma P1 excludes a regular bracket mate. We may now
assume `m=deg f>=2`.

Write `d=deg h`, with `d=-infinity` for `h=0`. If `d<=2n`, reduce `h(z)`
by `z^2=1+4x^2w` to the unique normal form

    F=sum_(j=0)^n (b_j(x)+c_j(x)v)w^j.

Its top `v w^n` coefficient is zero, and its top `w^n` coefficient is

    L(x)=c_n+4^n h_{2n} x^(2n),                            (2)

where `c_n` is the leading coefficient of `phi` and `h_{2n}=0` when
`d<2n`. Therefore `L(0)=c_n!=0`; any nonzero root of `L` is simple,
hence has multiplicity at most `N=2n`. These are exactly the hypotheses
of the reviewed Corollary VL-B with `M=n`. It excludes even a rational
Poisson mate, and in particular a regular one. The argument allows all
lower coefficients of `phi,f,h` and does not infer a critical point here.

## High-`z`-degree polar curve

It remains to handle `m,n>=2`, `f'(0)!=0`, and `d>=2n+1`. On `x!=0`, use
regular coordinates `(x,z)` and set `T=(z^2-1)/4`, `w=T/x^2`. The polar
equation `F_x=0` is

    x f'(x)=2w phi'(w).                                     (3)

After multiplication by `x^(2n)`, this is the polynomial equation

    P=x^(2n+1)f'(x)
      -2 sum_(j=1)^n j c_j T^j x^(2n-2j)=0.               (4)

Its leading `x` coefficient is `m*LC(f)!=0`, in degree `2n+m`;
all summands on the second line have `x`-degree at most `2n-2` for
fixed `z`. Hence `x` is integral over `C[z]` on every component, and
no component is vertical over the `z`-line. Let `C={P=0,x!=0}`. On it,

    R=F_z=h'(z)+z phi'(w)/(2x^2).                           (5)

We check every omitted place on the smooth projective normalization of
each component. If `z` is finite, integrality prevents a pole of `x`.
An omitted point has `x=0`; (4) then gives `T=0`, hence `z=±1`.
Let `p=ord(x)>0`. The relation (3) shows `w` cannot have a pole, because
its right side would have a pole while the left side has order `p`.
If `w` tends to a nonzero `w0`, then `phi'(w0)=0` and
`ord(phi'(w))=p`; the second term of (5) has order `-p`.
If `w` tends to zero, put `k=ord_0(phi')` and `r=ord(w)>0`.
Then (3) gives `p=(k+1)r`, while the second term of (5) has order
`kr-2p=-(k+2)r`. In both cases `h'(z)` is regular and `R` has a pole.

At a place over `z=infinity`, set `q=-ord(z)>0`. Equation (4) forces
`x` to have a pole; put `p=-ord(x)>0`. Equation (3) then forces `w` to
have a pole; put `r=-ord(w)>0`. Leading orders in (3) and
`z^2=1+4x^2w` give

    m p=n r,                  2q=2p+r,
    p=2n q/(2n+m),           r=2m q/(2n+m).                (6)

The second term of (5) has pole order

    (n-1)r+q-2p=lambda*q,
    lambda=((2n-1)m-2n)/(2n+m),   0<lambda<2n-1.          (7)

But `h'(z)` has pole order `(d-1)q>=2n q`. It dominates the other term,
so `R` has a pole at every infinity place as well.

Every normalized projective polar component has a pole of `R`, hence a
zero. Equations (5)--(7) show that every omitted place is a pole, so a
zero lies in `C`. There `F_x=F_z=0`; since `(x,z)` are local surface
coordinates, this is an actual critical point. A constant nonzero bracket
mate would make `dF` nowhere zero, a contradiction. This completes the
theorem for `n>=2`; the `deg phi<=1` case is the reviewed retained-line
restriction-degree obstruction.

The actual F endpoint `x^2w=v(v-a)`, `a!=0`, is identified by
`V=v/a`, `W=w/a^2`, so `x^2W=V(V-1)`. Form (1) is preserved under this
scaling. The proof relies on this dimension-two surface and its complete
polar curves; it does not apply to the three-dimensional Keller control.

**First remaining gap:** show that some nonzero constant pencil member
of every hypothetical bracket-one pair belongs to an excluded class, or
derive a different obstruction for genuinely mixed `x,w,z` monomials.
No such producer follows from this theorem.
