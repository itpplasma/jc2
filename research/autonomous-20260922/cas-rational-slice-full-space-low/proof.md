# Full logarithmic space for a rational-slice submersion

22 September 2026. AUTHOR-PROOF, not independently reviewed.
Owner: cas_rational_slice_full_space_low. Base: bd4c254e5d3f308c486f79cba26493db8985df54.

## Scope

This is an exact source-plane control, not a polynomial Keller pair. It tests
whether using the entire generic logarithmic space instead of a selected
submodule cures the source-unit-ideal failure for a submersion with a rational
Hamiltonian slice. It does not: the saturated full lattice below has a proper
principal source ideal. Consumer: the log_module_special_fibre_max checkpoint.
Closest reviewed control: ../log-module-exact-image-low/proof.md and its
review-astra/review.md. Unlike that selected rank-two module, this computation
identifies the whole generic space, but it fails the reviewed actual Keller
module's unit-ideal hypothesis. No implication about actual Keller sources is
refuted. The decisive geometry concerns complete curves, not surface fibres
of the three-dimensional control.

## Universal family and bracket

Let g>=1 be an integer, j=2g+1, n=g+1, and

    z=x^(g+1)y-1,  u=x z^2+x^(2g+1),
    q=-z/(j u x^g),  S=C[x,y],  B=C[u],  K=C(u).

The polynomial u is nonsingular: u_y=2x^(g+2)z. If x=0 then
u_x=1, and if z=0 with x nonzero then u_x=j x^(j-1) is nonzero.
Here and below brackets mean Jac(a,b)=a_x b_y-a_y b_x.
The rational slice has Jac(u,q)=-1; its negative has bracket +1.

An all-g independent chain-rule calculation proves the sign. On the generic
fibre z^2=u/x-x^(2g), with u held constant,

    d(z x^(-g))/dx = -j u/(2 z x^(g+2)),
    dq/dx = 1/(2 z x^(g+2)),
    Jac(u,x)=-2 x^(g+2)z.

Multiplication gives the claimed bracket. This is an identity of rational
functions, not an integration ansatz. The polynomial identity defining u
also gives x invertible in S tensor_B K because
x*(z^2+x^(2g))=u. The birational fibre coordinates are x and Y=xz,
with inverse y=(Y+x)/x^(g+2), and

    S tensor_B K = K[x,x^(-1),Y]/(Y^2-x(u-x^(2g+1))).

## Complete curve, all punctures, and all poles

The polynomial x(u-x^(2g+1)) is squarefree over K: x=0 is a simple
root and the other 2g+1 roots are distinct and nonzero. Its degree is
2g+2, so the smooth complete double cover C of the x-line has genus g
by Riemann--Hurwitz: 2g+2 simple branch points and no infinity branching.
The two points at infinity are K-rational, since the leading coefficient
is -1 and C contains its square roots. The removed source points are exactly
the point p0 above x=0 and these two infinity points.

At p0, ord(x)=2, ord(Y)=1, and ord(z)=-1. Thus
q=-Y/(j u x^(g+1)) has a pole of order 2g+1. At either infinity point,
ord(x)=-1, ord(Y)=-(g+1), and q is finite and nonzero, with values
opposite square roots of -1 divided by -j u. At each of the remaining
branch points Y=0, x is nonzero, and q has a simple zero. There are no
other poles or zeros. In particular the complete reduced mate-polar
marking is D=p0, not the full three-point source boundary.

The full generic logarithmic space is

    H^0(C,omega_C(p0)) = H^0(C,omega_C)
      = span_K { x^i dx/Y : 0<=i<g }.

For the first equality, a differential with at most one simple pole has
zero residue by the residue theorem, hence no pole. Alternatively
Riemann--Roch gives dimension g on both sides. The displayed basis follows
by checking regularity at branch points and the two infinity points; it has
g independent members, the genus. This explicitly includes all sections.

## Coefficient convention and exact saturation

Set alpha=dx/(2 x^(g+2) z). Then du wedge alpha=-dx wedge dy;
thus the coefficient convention du wedge eta=a dx wedge dy sends
x^i dx/Y to -2 x^(g+1+i). The sign does not change the coefficient space

    W = span_K {x^(g+1),...,x^(2g)} subset C(x,y).

Its entire polynomial lattice is exactly

    M = W intersect S = direct_sum_(i=0)^(g-1) B x^(g+1+i).       (*)

Here is a denominator-free saturation proof covering every special fibre.
Write N for the right side. For every c in C, its displayed generators
are C-linearly independent in S/(u-c). Indeed there is no nonzero
polynomial f(x) in the ideal (u-c): as a polynomial in y, u-c has degree
two with nonzero leading coefficient x^(2g+3), and multiplication by any
nonzero polynomial in C[x,y] cannot lower that y-degree. Therefore the
map C[x] -> S/(u-c) is injective, including c=0 and its reducible fibre.

If (u-c)s is in N, reducing its expression in the displayed generators
modulo u-c forces every scalar coefficient at c to vanish. Dividing those
B coefficients by u-c, then cancelling u-c in the domain S, gives s in N.
Factor any nonzero element of B into linear factors to conclude full
B-saturation. Every member of W intersect S has some nonzero B multiple
in N, so saturation proves (*). The generators are B-independent because
x is transcendental over K on the curve (equivalently u and x are
algebraically independent in S).

Consequently the full saturated coefficient lattice generates precisely

    S M = (x^(g+1)),

which is proper and vanishes along the whole line x=0. No denominator in
u repairs the source-unit-ideal failure. This is the exact decisive outcome.
The source fibre u=0 has three components x=0 and z=+/- i x^g; the degree
argument above deliberately avoids discarding any of them.

## Optional polynomial-mate exclusion for this family

There is no polynomial v with Jac(u,v)=1. If such v existed, then
Jac(u,v+q)=0. On the geometrically integral generic curve, the kernel of
a nonzero K-derivation of its function field is the algebraic closure of K
in that field: a transcendental constant would make the whole field a
finite separable extension of a constant subfield, forcing the derivation
to vanish. Geometric integrality makes this algebraic closure precisely K.
Thus v+q=h(u) for some h in C(u).

On the two components E_plus and E_minus given by z=+i x^g and z=-i x^g
of u=0, respectively, x is generically nonzero, u has valuation one,
and the residues of u*q are -i/j and +i/j. To make v=h(u)-q regular
along either component, h must have exactly a simple pole at zero, with
its coefficient of 1/u equal to the corresponding residue of u*q.
The two required coefficients differ. A higher pole cannot cancel q,
and a regular h cannot cancel its simple pole. This contradiction excludes
polynomial mates for the displayed family only. No novelty is asserted;
the packet's main checkpoint is the full-space source-ideal calculation.

## Exact computational checkpoint and limits

check.py uses SymPy 1.14.0 over characteristic-zero rational expressions,
with ambient variables x,y. It directly differentiates for j=3,5,7,
independently of the curve-coordinate chain rule. All three produce -1;
negating q supplies a +1 positive control and replacing q by xq supplies
a deliberately mutated negative control. It also checks the displayed
critical-point identities. The executable exits nonzero on any failure;
results.json records the successful run. Denominators in q are explicitly
j*u*x^g; no assertion says q is polynomial or regular on the entire plane.
The universal proof is the displayed symbolic argument, not extrapolation
from the three CAS instances. No authority file, index, commit or push is
changed. Fresh review is required before any evidence promotion.
