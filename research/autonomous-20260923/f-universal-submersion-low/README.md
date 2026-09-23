# Asymmetric submersion control; universal statement remains open

23 September 2026. Exact-computation evidence, not independently reviewed.
No universal theorem or bracket-one mate is asserted.
Source base: 9c4115618a3289517cc6b040c54c2ca66a1690c4.

On the actual surface S: z²−1=4x²w, take

    F=1+w²/2+z(w+w²/2)+2xw².

Its retained restrictions are w²+w+1 and 1−w, of degrees (2,1).
The ambient Jacobian-minor ideal over QQ is the unit ideal, as reproduced
by check.py. Since S is smooth, this proves that this particular F is a
regular submersion over C. It refutes a stronger statement requiring
both retained degrees at most one, but does not refute the requested
statement forbidding both degrees at least two. No novelty beyond the
read scoped dossier is asserted.

The construction uses F=H(w)+zK(w)+2xwM(w), with
H=1+w²/2, K=w+w²/2 and M=w. The identity
K²−wM²=H²−1 makes the two stationary values along a nondegenerate
w-conic H±sqrt(H²−1). This identity motivated the example; the oracle
does not use it, and instead constructs all three ambient minors.

There is also a short direct proof. At w=0,z=epsilon in {1,-1},
use local coordinates (x,w); the w derivative of F is epsilon, so
there is no critical point. For w nonzero, a critical point must first
be stationary on its w-conic. Put k=1+w/2. The conic tangent equation
gives z=-2xk, and the surface equation then gives
4x²(k²-w)=1. Thus x is nonzero. The stationary value is H+t, where
t=-w/(2x) is nonzero and t²=H²-1. Locally the stationary curve is
a graph over w because the equation for x has nonzero x derivative.
Its value derivative is w(1+H/t), which cannot vanish: w and t are
nonzero and H+t cannot be zero since H²-t²=1. A critical point of F
would give a zero of this derivative, a contradiction.

Changing the coefficient of xw² from 2 to 0 gives an actual critical
point (x,z,w)=(0,1,-1/2). The oracle checks this point directly as well
as checking the changed ideal is proper. This mutation retains exactly
the same two boundary polynomials.

The same construction with H=c+a w^n, a nonzero, cannot produce the
desired retained-degree pair when n>=3. If c² differs from one then
K(0) is nonzero. On w=0,z=±1 the tangential derivative in w is
H'(0)±K'(0)+2x M(0)±2x² K(0), which has a complex root; the other
tangential derivative is zero. If c=±1 and n>=3, the norm identity
forces K(0)=0. Avoiding a zero of the same derivative polynomial then
requires M(0)=0 and K'(0) nonzero. But K²−wM² then has order two
at zero, whereas H²−1 has order n, a contradiction. This only kills
the stated construction; it is not a universal polar argument.

The precise remaining obstruction is unchanged: for general A(x,w)+zB(x,w),
the polar curve can have arbitrary components and punctures. Neither the
quadratic rational-critical-value theorem nor the automorphism-orbit
bounded-coordinate lemma controls its critical values. The hostile
constant-boundary submersion already defeats an unrestricted infinity
pole count. No new normalization, all-degree critical-value bound, or
unit-ideal example with both retained degrees at least two was obtained.

Validation: python3 check.py; positive w control, negative w² control,
and a mutation removing the odd coupling. Each is checked using exact
QQ arithmetic and lexicographic variable order (z,x,w), without any
localization or saturation. Finite checks establish only these examples.
