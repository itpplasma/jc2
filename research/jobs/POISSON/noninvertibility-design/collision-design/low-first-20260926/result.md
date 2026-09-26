# Explicit decoder-fiber collision

## Scope and evidence

Job `POISSON/noninvertibility-design/collision-design`, consumer `POISSON_CANDIDATE_ADMISSION`. Reopened with the concrete decoder supplied by the controller:

`D=1+x^2 y`, `phi_2(x,y)=(q,w,r)=(xD,D^2,2y+x^2 y^2)`, with image relation `B_2: q^2 r = w(w-1)`.

## Exact collision certificate

Take the affine plane points `p=(1,0)` and `p'=(-1,-2)`. Direct exact evaluation gives

- at `p`: `D=1`, so `phi_2(p)=(1,1,0)`;
- at `p'`: `D=1+1*(-2)=-1`, so `q=(-1)(-1)=1`, `w=(-1)^2=1`, and `r=2(-2)+1*(-2)^2=0`, hence `phi_2(p')=(1,1,0)`.

The points are algebraically distinct: their first coordinates differ by `1-(-1)=2 != 0` in characteristic zero (also their second coordinates differ by `2`). The common image satisfies the stated surface equation exactly: `q^2 r=1*0=0=w(w-1)=1*0`.

Consequently, for every fixed `F,G in B_2`, the decoded plane map

`H(x,y) = (F(phi_2(x,y))/2, G(phi_2(x,y)))`

has `H(p)=H(p')=(F(1,1,0)/2,G(1,1,0))`. This is an exact noninjectivity certificate for that composite plane map, independent of the coefficients of `F,G`; in particular it applies if the same native pair additionally satisfies bracket one.

## Scope boundary / first gap

This collision is in a fiber of `phi_2`. It does **not** show that the native map `(F,G)` on `Spec(B_2)` is noninjective: both plane points represent the same native point `(q,w,r)=(1,1,0)`. Nor does this produce or establish existence of any bracket-one native pair.

## Next distinct test

For a concrete admitted `F,G`, test native noninjectivity on `Spec(B_2)` by finding two distinct native points in `B_2` with equal `(F,G)` values, using the doubled native source and an algebraic distinctness chart. This decoder-fiber certificate alone cannot discharge that test.
