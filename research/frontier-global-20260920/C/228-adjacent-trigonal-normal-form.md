# Adjacent trigonal cusp orders: uniform normal form

21 September 2026. AUTHOR-PROOF; review pending. Consumer: real trigonal
corridor C218, after the separate canonical-geometry theorem is reviewed.

## Statement

For every m>=1, a polynomial parametrization of degrees (3,3m+2) with
two distinct finite unibranch points of types A_(2m) and A_(2m+2) is
polynomial-target equivalent, after an affine parameter change, to

    p=t^3/3-t^2/2,
    Q_0=(t-1)^2,
    Q_(j+1)(t)=integral_0^t p'(z)Q_j(z) dz,
    (p,Q_m).

The smaller-order cusp is placed at t=0, the larger at t=1. The normal
form alone does not certify the residual singularities or a source
exclusion. The separate Wronskian packet is intended to supply those
geometric inputs to the reviewed C218 corridor theorem.

## Proof

The map to the image is finite because t is integral over C[p]. Its
generic degree divides both 3 and 3m+2, so it is birational. Thus A1 is
the normalization. The two singular points have distinct parameters
where p' vanishes; both roots of p' are consequently simple.

An affine parameter change sends the smaller cusp to 0 and the larger
to 1. An affine first-target-coordinate change gives the displayed p.
Retain q for the second coordinate, of degree 3m+2, and set D=(1/p')d/dt.

At each endpoint take the analytic coordinate w with p-p(c)=w^2.
The A_(2m) germ has first odd exponent 2m+1 in q(w), and the A_(2m+2)
germ has first odd exponent 2m+3. This is the fixed transverse
multiplicity-two calculation proved in C214 and reviewed in C215.
Applying D=(1/(2w))d/dw lowers each first odd exponent by two.

For each j<m, (D^j q)' vanishes at both 0 and 1: both first odd
exponents remain at least three, and even terms have zero derivative
there. Induction therefore divides by the squarefree p'=t(t-1)
inside C[t]. Every D^j q for j<=m is polynomial and its degree is
3m+2-3j. Thus R=D^m q is a quadratic with nonzero leading coefficient.

At t=1 its first odd local exponent is still three. Hence R'(1)=0.
It follows that R=a(t-1)^2+b with a!=0. Since D^m Q_m=Q_0,
D^m(q-aQ_m)=b. Repeated polynomial integration with respect to p
gives q=aQ_m+A(p), with deg A<=m.

The target automorphism (u,v)->(u,(v-A(u))/a) has polynomial inverse
(u,v)->(u,av+A(u)) and constant nonzero Jacobian. It takes the original
image exactly to (p,Q_m). The parameter change changes only its
description, not the curve. This proves the whole stated complex
coefficient stratum, not merely a selected real member. QED.

## Intended source composition and boundary

If the canonical (p,Q_m) is shown to have no other finite singularities
except ordinary nodes, no extra endpoint preimages, and no node preimage
in (0,1), it satisfies every hypothesis of C218. A Keller map with this
complete nonproper divisor can be postcomposed with the target
automorphism above. Its source and generic degree are unchanged, and its
nonproper divisor is transported by equality because the automorphism
is proper. C218 then excludes every mu>1 by 1=n0+n1-d and n0+n1<=d.

This paragraph remains a conditional application until the independent
canonical-geometry theorem passes review. Additional nonproper
components, arbitrary unequal cusp orders, other degrees, and universal
JC2 coverage are not asserted.
