# Darboux triad: bounded algebraic checkpoint

22 September 2026. Astra Low author, base
`08cd5b15e16ce2ead2d14c17cf7a79fda9b77767`.
**AUTHOR-PROOF, not independently reviewed. Universal checkpoint OPEN.**
Application to a Keller source remains conditional on the separate residue
adapter review. No authoritative state is changed here.

The target is nonexistence of polynomials u,A,B with A,B,B-A nonzero,
(A,B)=(u_x,u_y)=(1), C(u,B/(B-A))=C(x,y), and

    B D(A)-A D(B)=AB(B-A),   D=Jac(u,-).

## Elementary reduction

Comaximality gives D(A)=Ac and D(B)=Be for polynomials c,e, with
c-e=B-A. Thus D(B-A)=(B-A)(e-A). Each irreducible component of
the three divisors is invariant under D, hence vertical for u: on its
smooth generic point D is tangent and nonzero (du is nowhere zero), and
annihilates u. In characteristic zero this makes the restriction of u
constant. On the generic u-fibre, A,B,B-A are therefore units.

Writing t=B/(B-A), the PDE gives

    D(t)=AB/(B-A),  A=D(t)/t,  B=D(t)/(t-1).

Consequently t=0,1,infinity are three distinct punctures on the generic
rational fibre. This alone does not contradict nonsingularity.

## Arbitrarily many split punctures, and an exact excluded family

Let n>=1 and let f in C[z] be squarefree with f(0)!=0. Set

    z=x^n y,   u=x f(z).

Then u_x=f(z)+n z f'(z), u_y=x^(n+1) f'(z). If x=0, u_x=f(0)!=0;
if x!=0 and u_y=0, squarefreeness gives u_x=f(z)!=0. Thus du never
vanishes. Moreover C(u,z)=C(x,y), since

    x=u/f(z),  y=z f(z)^n/u^n,  D(z)=x^n f(z).

For K=C(u), the generic fibre ring is exactly
K[z,1/f(z)]. Its punctures are the roots of f and infinity, all K-rational.
Their number is arbitrarily large. Thus neither nonsingularity nor
nonsingularity plus birationality bounds the split punctures by two.

Nevertheless the full triad is impossible for every u in this family.
Indeed C(u,t)=C(u,z) makes t a Möbius function of z over K. Since
t,t-1 and their inverses are units on the generic fibre, its zero,
one-point, and pole are distinct members of the constant puncture set.
The unique Möbius transformation taking those three constant points to
0,1,infinity has constant coefficients. Hence t is in C(z).

The logarithmic derivatives t'/t and t'/(t-1) have only simple finite
poles, all among the roots of squarefree f. Therefore

    A=x^n [f(z)t'(z)/t(z)],
    B=x^n [f(z)t'(z)/(t(z)-1)]

are both divisible by x^n: the bracketed expressions are polynomials
in z. This contradicts (A,B)=(1). If the puncture set has fewer than
three elements, the earlier three-puncture requirement already excludes it.

## First unresolved bridge / Max handoff

No classification or reduction from an arbitrary nonsingular rational
polynomial u to this family has been established or assumed. The exact
missing universal step is: force a common zero of the two polynomial
logarithmic Hamiltonian derivatives D(t)/t and D(t)/(t-1), when t is a
birational generic-fibre coordinate and the three marked punctures are
split. A common factor x^n provides that obstruction in the family above.
Nonsingularity does not make u a coordinate, and D has not been assumed
locally nilpotent or to have a polynomial slice. A general classification
claim would need its own proof or checked source and actual applicability.

No finite coefficient search, computational certificate, independent
review, or universal contradiction is claimed. The supplied near-control
u=-x^3 y^2+x^2 y+xy, A=x, B=x^2 y-1 still fails nonsingularity at
the stated points, so it does not refute the full checkpoint.
