# Complete torsion module for an arbitrary polynomial plane submersion

Date: 2026-09-16. Independently derived from the component-principal-part mechanism in the attached other-agent packet and the preceding full Danielewski cokernel calculation. No claim of literature priority is made. This is an unrestricted theorem about polynomial submersions, not a proof of JC2.

## Theorem

Let A=C[x,y], let P be a nonconstant polynomial with (P_x,P_y)=A, put D=J(P,-), and regard

    M=A/D(A)

as a C[P]-module. Its torsion submodule is

    T(M)={ [h] : a(P)[h]=0 for some nonzero a in C[t] }.

For c in C let C_(c,1),...,C_(c,r_c) be the irreducible components of P=c and put p_c=P-c. Define

    E_c=C[p_c,p_c^(-1)]/C[p_c],

with C[P]-action through P=c+p_c. There is a canonical C[P]-linear isomorphism

    T(M) = direct_sum_c (E_c^(r_c) / diagonal(E_c)).       (1)

Choosing one component in each fibre identifies its summand with E_c^(r_c-1). Each vector has finite support in c and finite negative-power support at each c.

Consequences:

1. A single reducible fibre produces torsion of EVERY positive order (P-c)^m, for the SAME fixed polynomial P.
2. The torsion module is divisible: a(P)T(M)=T(M) for every nonzero a.
3. Every torsion class maps to zero in M/(P-c)^N M, for every c and N. Thus finite base-thickenings cannot detect this entire obstruction module.
4. h represents torsion exactly when Dh=... is NOT the correct test; the correct test is that h has a rational primitive R with D R=h. The map in (1) records the componentwise polar principal parts of that primitive, modulo the common diagonal parts.

## Proof

### 1. Constants of the rational derivation

We first prove ker(D:C(x,y)->C(x,y))=C(P).

Let L be the relative algebraic closure of C(P) in C(x,y). Normalize C[P] in L. Its coordinate ring embeds in A, since its elements are integral over C[P] and A is integrally closed. The resulting smooth affine curve C' is dominated by A^2. Restrict this morphism to an affine line on which P is nonconstant. It gives a nonconstant map A^1 -> C'.

After smooth projective completion this extends to a nonconstant finite map P^1 -> Cbar'. Consequently Cbar' has genus zero. Every omitted point of Cbar' has all its preimages in the single omitted point infinity of the source line. Hence C' has at most one omitted point. It has at least one because it is a positive-dimensional affine curve. Therefore C'=A^1 and

    L=C(H), P=f(H), H in A, f in C[t].

If deg(f)>1, choose a root a of f'. The nonempty fibre H=a would consist of critical points of P, a contradiction. Thus L=C(P).

A D-constant in C(x,y) is algebraic over C(P): otherwise D would vanish on a transcendence basis and hence on the finite separable extension C(x,y), although D is nonzero. This proves the claimed kernel identity.

### 2. From torsion to a rational primitive

If a(P)h=Dg, then R=g/a(P) satisfies DR=h. Conversely, if DR=h is polynomial, the pole argument below shows that some nonzero a(P) clears all its poles, whence a(P)h=D(a(P)R). Thus [h] is torsion.

For clarity, the general pole argument is included. At an irreducible polar divisor f=0 of R, write R=f^(-m)u with u a unit in the generic discrete valuation ring. If f does not divide Df, the term -m f^(-m-1)u Df has valuation -m-1, less than that of f^(-m)Du. This contradicts polynomiality of DR. Hence f divides Df. The induced derivation on the function field of f=0 is nonzero, because otherwise the ambient vector field would vanish on that curve, contrary to (P_x,P_y)=A. Its constant field is C, so DP=0 implies that P is constant on this curve. Thus f divides P-c for some c.

Every fibre of P is smooth. Its components are reduced and pairwise disjoint. Near one component C of P=c, multiplication by a sufficient power p_c^m makes R regular along the whole component. Since D(p_c)=0,

    D(p_c^m R)=p_c^m h.

The restriction of p_c^m R to C is therefore constant. Subtract that constant times p_c^(-m) and repeat. This gives the entire principal part

    pp_(c,i)(R)=sum_(j>=1) lambda_(c,i,j) p_c^(-j),
    lambda_(c,i,j) in C.                              (2)

All sums are finite. A polynomial in P clears all the finitely many polar divisors.

### 3. A well-defined injective map

Send [h] in T(M) to the tuple of (2), modulo the diagonal at each c.

Two rational primitives of h differ by an element of C(P), by step 1. Such a rational function contributes precisely diagonal principal parts. Replacing h by h+Da changes a primitive by the polynomial a, which contributes none. Thus the map is well-defined. Multiplying h and its primitive by b(P) proves C[P]-linearity.

If all principal-part vectors are diagonal, choose a rational f(P) with exactly those common principal parts. Then R-f(P) has no affine polar divisor. Since A is a polynomial UFD, R-f(P) is polynomial. Its D-derivative is h, so [h]=0. This proves injectivity.

### 4. Surjectivity by an exact Chinese-remainder construction

Fix c and any desired finite principal parts on its r components. Choose m at least their largest pole order and write

    P-c=constant * product_(i=1)^r f_i,
    A_i(P)=sum_(j=1)^m lambda_(i,j)(P-c)^(m-j).

The ideals (f_i^m) are pairwise comaximal because the fibre components are disjoint. The Chinese remainder theorem supplies a polynomial a in A with

    a = A_i(P) mod f_i^m for every i.                  (3)

Because D(P-c)=0 and the factors are relatively prime, f_i divides Df_i. Hence D preserves every ideal (f_i^m). Applying D to (3) gives

    Da in intersection_i(f_i^m) = ((P-c)^m).

Therefore

    R=a/(P-c)^m, h=Da/(P-c)^m

satisfy h in A and DR=h. The prescribed congruences give exactly the requested principal parts at each component. There are no other polar fibres. Sum this construction over the finitely many requested c. It realizes every element of the right hand side of (1), proving surjectivity. QED.

## Divisibility and arbitrarily deep torsion

In E_c multiplication by p_c is onto, while p_c^m annihilates [p_c^(-m)] and no lower power does. A polynomial b(P) with b(c)!=0 acts invertibly on each finite principal-part space (equivalently, invert its Taylor series and truncate). Thus every nonzero b(P) acts surjectively on E_c, and therefore on (1).

For any fixed c with r_c>=2, the vector with p_c^(-m) on one component and zero on another is nonzero modulo the diagonal and has annihilator exactly ((P-c)^m). Step 4 supplies an actual polynomial h realizing it. This proves the first two consequences. Since T(M)=(P-c)^N T(M) is contained in (P-c)^N M, its image in every indicated finite quotient is zero.

## What this does and does not identify

For the Danielewski q-Hamiltonian all of its cokernel is torsion, and the previously obtained module M_n=C[q,q^(-1)]/q^n C[q] is isomorphic to E_0 by multiplying representatives by q^(-n). Thus the two calculations are literally the same component-principal-part module, not merely analogous residue slogans.

For a general plane submersion, (1) describes the TORSION submodule only. It does not compute the torsion-free generic-fibre cohomology part. For an actual Keller pair, the unit class [1] is already zero because D(Q/kappa)=1. Formula (1) does not imply that all finite-valued missing points of the generic fibre are unramified. No such implication is asserted.
