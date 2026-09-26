# Inverse obstruction result

## Scope

For the supplied decoder

\[
\phi_2(x,y)=(q,w,r)=(xD,D^2,2y+x^2y^2),\qquad D=1+x^2y,
\]
with target surface
\[
B_2:\ q^2r=w(w-1),
\]
the distinct plane points `p=(1,0)` and `p'=(-1,-2)` give an exact collision under `φ₂`.

At `p`, `D=1`, hence `φ₂(p)=(1,1,0)`. At `p'`, `D=1+1\cdot(-2)=-1`, hence `q=(-1)(-1)=1`, `w=(-1)^2=1`, and `r=2(-2)+1\cdot(-2)^2=0`, so `φ₂(p')=(1,1,0)` as well. The points are distinct and the shared image satisfies the target equation: `q²r=0=w(w-1)`.

## Consequence for decoded plane maps

For every pair of functions `F,G ∈ B₂`, the decoded plane pair
\[
P=F\circ\phi_2/2,\qquad Q=G\circ\phi_2
\]
sends `p` and `p'` to the same value, since their `φ₂` images agree. Thus the plane map `(x,y)↦(P(x,y),Q(x,y))` is noninjective and cannot have a polynomial inverse. This is an exact, coordinate-independent obstruction for every such decoded plane pair, independent of whether its Jacobian bracket is one.

If a same native pair `F,G` also satisfies the bracket-one condition, that condition is compatible with this decoded-plane collision: it does not remove the collision. This does not establish that any such bracket-one pair exists.

## Scope limit and next distinct test

The collision is under `φ₂`; it does not imply that the native map `(F,G)` on `B₂` is noninjective. Do not use it as a native-map noninvertibility certificate or as an unrestricted JC2 conclusion. The next distinct test is to supply a concrete `F,G`, verify exact native membership and bracket one, and separately check whether `(F,G)` itself has an obstruction. The present collision already settles noninvertibility of its decoded plane pair whenever such `F,G` are used.
