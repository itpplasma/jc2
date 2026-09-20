# E2: finite-value motion, infinity poles, and exact high-genus controls

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE for the stated theorem/control scope; reviewed in `04-luna-review.md`.**
Novelty: **NOVELTY-UNRESOLVED**; the ingredients are classical branched-cover deformation and Riemann--Roch theory. This note continues 01-logarithmic-lift-obstruction.md, not a new status dashboard. No JC2 conclusion is claimed.

## 1. A computable subspace of the full logarithmic-lift problem

Retain C,q,S,delta from E1. Let Delta(r,T) in k[T] be the monic squarefree polynomial of the DISTINCT finite values q(S_fin), with all conjugates. These include unramified omitted points; a branch-discriminant alone is insufficient when additional finite points are omitted. Use the actual normalization, not the discriminant of an arbitrary nonmaximal order.

Assume Delta has positive T-degree. Separability gives the unique residue class

    c = -Delta_r * (Delta_T)^(-1) mod Delta,
    deg_T c < deg_T Delta.                               (V1)

At each root alpha, differentiating Delta(r,alpha)=0 proves

    c(r,alpha)=delta(alpha).

For h=c(r,q), the finite jet conditions of E1 are satisfied: q-alpha has order e, so c(r,q)-delta(alpha) has order at least e. ALL polynomial h=a(r,q) satisfying those conditions form the congruence class

    a = c mod Delta.                                    (V2)

Multiplicities e are not being discarded here: q-alpha=O(z^e) proves that this value condition supplies exactly the needed e-jet for a polynomial in q.

At a pole q=u z^(-m), a polynomial a(r,q) of degree d>=2 gives

    ord_z (D0+a(q)Dq)(z) = 1-m(d-1).                    (V3)

Indeed q_z has order -m-1, delta_0 q has order at least -m, and the leading term of a(q) has order -md; the last term dominates when d>=2. For d<=1 the coefficient belongs to z K[[z]]. For d=2,m=1 it is regular but NOT tangent to the marked point; for all other d>=2 cases it has a pole.

Therefore a logarithmic lift with h in k[q] exists iff (V2) has an affine-linear representative. If deg Delta>=2, this is equivalent to deg c<=1. If deg Delta=1 it always has a constant representative; if S_fin is empty there is no finite value condition.

This polynomial-in-q test is ONLY A SUFFICIENT SUBSPACE of the full E1 test unless L(E)=span{1,q}. Its failure does not exclude solutions h in L(E) that are not polynomials in q. Every use must either prove that span is complete or use the full Riemann--Roch evaluation matrix.

## 2. An all-genus localized etale control with a NONZERO obstruction

Fix odd n>=5 and put

    X = Spec C[x,y,y^(-1)],
    r = y^2-x^n-x,        q=x.

The map (r,q):X->A2 is etale, since its determinant in (x,y) is -2y, a unit on X. It is NOT a polynomial Keller pair on the whole plane: -2y is nonconstant and X has a nonconstant unit. Its target-translation lifts commute, as they are lifts across a finite separable extension of commuting derivations.

The projective generic r-fiber has equation

    y^2=q^n+q+r,

of genus (n-1)/2. Its finite omitted points are the n simple branch points y=0, all with e=2; it has one point at infinity, with q-pole order 2. Thus E=2 infinity.

The basis of L(2 infinity) is exactly {1,q}. To see completeness, a function with poles only at infinity is in the affine curve ring and has a unique expression A(q)+y B(q). Pole orders of the two terms have different parity: q has order 2 and y has order n. No y-term can have pole order <=2, and A has degree <=1.

Consequently the polynomial-in-q test is the FULL logarithmic-lift test on this family. Here

    Delta=T^n+T+r,     Delta_r=1,     Delta_T=nT^(n-1)+1.

No affine aT+b solves

    1+(aT+b)(nT^(n-1)+1)=0 mod Delta.                   (V4)

If it did, comparison with a multiple lambda Delta gives lambda=na from degree n, b=0 from degree n-1, and a=na from degree 1. Hence a=b=0, contradicting the constant coefficient 1. This argument is valid for all n>=3; n>=5 gives the intended high-genus range.

Thus the full obstruction o_log is NONZERO on these localized etale high-genus sources. Etaleness, commuting target lifts, an affine coframe and high genus do NOT force its vanishing. A proof for a Keller plane must use more than those properties.

The displayed family is a control, not a counterexample to JC2. The original plane map has critical points on y=0, which were removed.

## 3. An all-genus control with ZERO generic obstruction but a base pole

Now take the same X and odd n>=5, with

    r=y^2-x^n,      q=x,      Delta=T^n+r.

The full L(E) basis is again {1,q}, but this time

    c=T/(nr),
    1+c Delta_T = Delta/r.                            (V5)

So the unique generic logarithmic lift exists. In source coordinates it is

    V = (x/n * partial_x + y/2 * partial_y)/r.          (V6)

Direct differentiation gives V(r)=1 and V(q)=q/(nr). At a generic point of the fiber r=0 in X, its numerator is nonzero and (V6) has a pole. No alternative generic logarithmic lift removes this pole, because uniqueness was proved in E1.

The generic compactified fiber has genus (n-1)/2, while y^2=x^n at r=0 has rational normalization. The special affine fiber in X is smooth and irreducible (the singular point at the origin has been removed). Thus even zero generic obstruction does NOT imply constant genus at all values, and commuting regular lifts on the affine source do not imply a compactified lift regular at every parameter.

A ramified parameter change r=s^n does not solve the original problem: one must continue lifting d/dr, whose extension has a pole relative to d/ds. Replacing it by d/ds silently changes the target condition.

## 4. Representation control for the former invariant-cycle shortcut

Let H be a 2g-dimensional rational symplectic vector space with basis e_i,f_i. For every basis vector v use the transvection

    T_v(w)=w+<w,v>v.

Each T_v is symplectic, has T_v-I of rank one and (T_v-I)^2=0. But

    intersection_v ker(T_v-I)=0,

because the symplectic pairing is nondegenerate and the v span H. Thus nontrivial local vanishing-cycle operators, even of Picard--Lefschetz transvection type, need NOT produce any common invariant class.

This is a representation control only, not a constructed polynomial fibration. It retires only the bare inference 'vanishing cycles => a global fixed class'. Any restored invariant-cycle route must supply a new Keller/source-specific relation among the actual transported cycles.

## 5. Positive and mutation controls required of implementations

- A polynomial automorphism, for example P=x+y^2, Q=y, has an empty finite omitted-value set and a regular generic lift; do not label genus zero itself contradictory.
- (V4) must reject affine compatibility, whereas (V5) must accept it and retain the denominator r.
- Dropping an omitted unramified point or combining distinct jet factors with equal q-value requires an explicit proof, never an array deduplication.
- Replacing the full jet class by only value data is justified for h in k[q], not for arbitrary h in L(E).
- A generic-rank computation cannot establish a statement at every parameter value. Retain every denominator, discriminant zero and degree drop for the special-fiber lane.

## 6. Consumer and remaining problem

The implemented discovery target is now two exact problems, not the old vague connection argument:

    E-GENERIC: for the actual reduced Keller source,
       force [j]=0 in the FULL Riemann--Roch jet cokernel,
       or find another source-global contradiction.

    E-SPECIAL: if the unique generic lift exists,
       control its poles across every finite exceptional r
       on one compactification of the original source.

The first control defeats a coframe-only proof of E-GENERIC. The second defeats generic-to-global completion without E-SPECIAL. Neither refutes a proof using the entire polynomial plane.

All algebraic examples and local formulas here are independently written. Riemann--Roch source: Stacks tag 0B5B. The final constant-genus consumer is Chau, arXiv:1005.3866v2, Theorem 3 (published Ann. Polon. Math. 105 (2012), 13--19), already in the repository bibliography.
