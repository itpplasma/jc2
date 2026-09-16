# Arbitrary-genus rational Jacobian controls and a rational-precomposition obstruction

Date: 2026-09-16. Status: complete proofs below; independent review pending. No claim of historical priority. This is a countercontrol to proposed proof steps, NOT a polynomial Keller counterexample or a proof of JC2.

## 1. A rational Jacobian pair whose polynomial first component has any prescribed positive genus

For any integer g>=1 put d=2g and define

    z=x^2 y,
    f(z)=1+z^d,
    H(z)=z+z^(d+1)/(d+1),
    u=x f(z),
    P_g=u+u^2+H(z),
    R_g=1/u.                                                    (G1)

Then P_g is a polynomial submersion on the ENTIRE affine plane, J(P_g,R_g)=1 as a rational identity, and the smooth projective geometric generic P_g-fibre has genus exactly g. Moreover

    [C(x,y):C(P_g,R_g)]=2g+1.                                   (G2)

### Proof of the Jacobian and submersion assertions

Directly J(u,z)=x^2 f(z), and H'=f. Hence

    J(P_g,u)=f(z)J(z,u)=-x^2 f(z)^2=-u^2,
    J(P_g,1/u)=1.

If x!=0 and f!=0, (u,z) are local coordinates and dP_g=(1+2u)du+f dz cannot vanish. If x=0, then z=0, du=dx, dz=0 and dP_g=dx. If f=0, then x!=0, z is a nonzero simple root of f, u=0, du=x f'(z)dz and dz has a nonzero dy coefficient x^2. Therefore dP_g=du!=0 there. These cases cover the plane.

### Proof of the genus and degree assertions

C(x,y)=C(u,z), with inverse rational formulas x=u/f(z), y=z f(z)^2/u^2. Over K=C(p), the generic fibre is birational to

    u^2+u+H(z)=p,
    v^2=1+4p-4H(z), v=2u+1.                                    (G3)

The polynomial on the right has odd degree d+1=2g+1 and is square-free over K: a repeated zero would be a root of f, and would require p=H(z)-1/4, a constant, contradicting transcendence of p. Over the algebraic closure of K this is a degree-two cover of P^1_z with 2g+1 finite simple branch points and one branch point at infinity. Riemann--Hurwitz gives 2g(C)-2=-4+(2g+2), hence g(C)=g. The curve is geometrically integral because the odd-degree square-free right side is not a square.

Finally C(P_g,R_g)=C(P_g,u). Over C(u), the polynomial map z -> H(z) has degree d+1; subtracting u+u^2 does not change it. This proves G2.

External theorem used: Riemann--Hurwitz for a nonconstant separable morphism of smooth proper geometrically integral curves. These hypotheses hold for the normalization/completion of G3 over the algebraic closure of C(p), in characteristic zero. See Stacks Project, Lemma 53.12.2, https://stacks.math.columbia.edu/tag/0C1D . No completeness or one-place condition is assumed.

## 2. Exact complete missing-point ramification inventory

For generic p the original affine fibre is exactly the part of G3 with u f(z)!=0. Indeed the inverse formulas above are regular there. Conversely x is nonzero on the generic original fibre since x=0 gives P_g=0, and f(z) is nonzero since f=0 gives one of the constant values H(zeta), zeta^d=-1. Thus u=x f is also nonzero.

Its missing points on the smooth projective completion are:

(a) u=0: H(z)=p has d+1 distinct roots, none a root of f. Here u is a uniformizer and R_g=1/u has a simple pole. Therefore N=d+1 and there are d+1 poles.

(b) f(z)=0: for every root zeta of f there are two distinct nonzero u-values solving u^2+u+H(zeta)=p, and 1+2u!=0. Since H'(zeta)=0 and H''(zeta)=f'(zeta)!=0, u-u_0 has order two in z-zeta. Hence R_g-R_g(b) has order two. These are 2d finite-valued missing points, each with ramification index two.

(c) The single point at infinity of G3: z has pole order two and u has pole order d+1. Therefore R_g has finite value zero and ramification index d+1 there.

There are no other critical points of R_g, because on G3 at a finite point with u f(z)!=0 the identity (1+2u)du+f dz=0 makes du nonzero as a differential. Consequently the total finite-end defect is

    sum_(finite-valued missing b) (e_b-1)=2d+d=3d=6g.            (G4)

This independently agrees with 2g-2+N+#poles = 2g-2+2(2g+1)=6g.

Thus generic-fibre exactness of the time differential does not force genus zero, and it does not bound finite-end ramification. The obstruction is not confined to low genus.

## 3. The affine principal parts are only simple

The polar divisor of R_g is u=0, consisting of L={x=0} and C_zeta={x^2 y=zeta} for zeta^d=-1. They lie in distinct P_g-fibres:

    P_g|L=0,
    P_g|C_zeta=c_zeta=H(zeta)=d*zeta/(d+1).

Along L, P_g=u+O(u^2). Along C_zeta, P_g-c_zeta=u+O(u^2), since H-H(zeta) vanishes to order two and x is a unit near C_zeta. Therefore the complete affine principal parts are 1/P_g on L, and 1/(P_g-c_zeta) on C_zeta.

Each of these fibres also has a component on which R_g is regular. For L, divide P_g by x; the quotient is nonconstant and is 1 along L. For C_zeta, divide P_g-c_zeta by x^2y-zeta. The quotient is nonconstant, and the submersion assertion makes it nonzero everywhere on C_zeta. Its zero locus is therefore a nonempty disjoint union of other fibre components. No other component of u=0 has the same P_g-value.

By the component-resolved descent theorem reconstructed in 03-torsion-classification.md, P_g has NO polynomial Jacobian-one mate. This excludes every alternative rational primitive after polynomial descent, not just R_g itself. The exact annihilator of [1] in C[x,y]/J(P_g,C[x,y]) is

    ( P_g * product_(zeta^d=-1) (P_g-c_zeta) ).                  (G5)

All roots in this annihilator are simple, although the generic genus g and the finite-end defect 6g are unbounded.

## 4. No dominant RATIONAL reparameterization can make this pair polynomial Keller

This is stronger for G1 than the attached theorem excluding polynomial precomposition.

THEOREM. There is no dominant rational map T:A^2 -->> A^2 such that both P_g o T and R_g o T are polynomial and have constant nonzero Jacobian.

PROOF. Put V=R_g o T, U=u o T=1/V, Z=z o T. Dominance makes V nonconstant. Suppose the pulled-back pair is Keller. Then V is a polynomial submersion, so every irreducible component E of V=0 has ord_E V=1. (A repeated factor would make both partial derivatives vanish along E.) Such a component exists because a nonconstant complex polynomial has a zero.

The identity P_g o T=V^-1+V^-2+H(Z) implies that H(Z) has pole order exactly two along E: V^-2 is its uniquely leading pole term, and P_g o T is regular. Thus Z has a pole along E. A polynomial H of degree d+1 applied to a rational function with pole order h>=1 has pole order (d+1)h, since its highest power uniquely dominates. Therefore (d+1)h=2. But d+1=2g+1>=3. Contradiction. QED.

No assumption that T is polynomial, invertible, proper, or symplectic was used. Polynomial target automorphisms cannot evade the result: applying their polynomial inverse would recover the untransformed pulled-back pair, and the nonzero-constant-Jacobian property is preserved.

## 5. A small literal instance

For g=1,

    P_1=x^10 y^4 + (1/3)x^6 y^3 + 2x^6 y^2 + x^5 y^2
        + x^2 y + x^2 + x,
    R_1=1/(x+x^5 y^2).

Its rational Jacobian is one; P_1 is a submersion; its generic fibre has genus one; field degree is three; finite-end ramification is 2+2+2+2+2=6, with the last contribution coming from index three at infinity. R_1 is not a polynomial.

## Scope and consequence for the proposed bridge

The module bridge of 03 is exact. A bridge from vanishing affine principal parts to absence of finite-end ramification is still unproved. G1 shows that rational exactness alone leaves arbitrary genus and ramification, even with only simple affine poles. The rational-precomposition theorem rules out a natural way to repair these examples; it does not rule out all possible JC2 counterexamples, and it does not prove the weight division assertion for B_2.
