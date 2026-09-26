# A smooth, finite free normalization with a genuine connection pole

8 September 2026. PROVED HERE, with exact symbolic identities replayed; independent review pending. The original three-variable map is not new. No historical priority is asserted for the normalization calculation. This is a negative calibration theorem, not a JC2 counterexample.

## Theorem C

Set h=1+xy and define the ORIGINAL polynomial map

    a=h^3 z+y^2 h(4+3xy),
    b=y+3x h^2 z+3xy^2(4+3xy),
    c=2x-3x^2 y-x^3 z.

It has Jacobian -2, generic field degree three, and the three distinct points

    (0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2)

have common image (-1/4,0,0). Its entire finite normalization over R3=C[a,b,c] is the smooth algebra

    A=R3[W,V]/(W^2-2W-cV,
                 WV+bW-2ac,
                 V^2+bV-2aW+4a).                       (C1)

It is FREE of rank three, with basis 1,W,V. The trace discriminant in that basis is

    Delta=4b^2-4cb^3-64a+72abc-108a^2 c^2.              (C2)

Despite smoothness, Cohen-Macaulayness, and finite freeness, the lift of partial_a to its fraction field does NOT preserve A. This failure is already visible at a smooth point of the normalization. One original source coordinate, y, even belongs to A.

## 1. Exact original map and field certificate

The determinant and the three images are direct rational-polynomial identities, checked by research/check_controls.py. They can also be verified by expansion; no numerical approximation or characteristic-p polynomial representation is used.

In C(x,y,z), put t=y+1/x. Exact substitution gives

    g(t)=c t^3-2t^2+b t-2a=0,
    g'(t)=3c t^2-4t+b=2/x.                            (C3)

Consequently

    x=2/g'(t), y=t-1/x,
    z=(2-3xy-c/x)/x^2.                               (C4)

The nonzero Jacobian makes a,b,c algebraically independent: differentiating a polynomial relation of minimal degree and using the invertible Jacobian forces both the relation's partial derivatives and then the relation to be constant. Thus R3 really is a polynomial ring.

Over the field C(b,c), the polynomial g is linear in a, and its quotient ring in C(b,c)[a,t] is C(b,c)[t], a domain. Hence g is irreducible there. Its coefficients as a polynomial in t are primitive over C(b,c)[a], so Gauss's lemma makes it irreducible over C(a,b,c). Equations (C3)-(C4) prove

    C(x,y,z)=C(a,b,c)(t), [C(x,y,z):C(a,b,c)]=3.

This is generic field degree, not polynomial degree. Formula (C4) is used only in the field; it is not called a polynomial inverse.

## 2. Two integral generators and their full multiplication table

Inside the ORIGINAL source polynomial ring define

    w=h(2-3xy-x^2 z),
    v=-h(y+3xy^2+xz+x^2 yz).

In the field these equal

    w=ct, v=ct^2-2t.

Equation g=0 gives, with no division in the resulting identities,

    w^2=2w+cv,
    wv=-bw+2ac,
    v^2=2aw-bv-4a.                                   (C5)

They are separately checked in C[x,y,z]. Every monomial in W,V reduces using (C5) to an R3-linear combination of 1,W,V. These three elements are linearly independent over C(a,b,c): in the field basis 1,t,t^2 the change of basis has determinant c^2, which is nonzero in the field. Thus the abstract quotient (C1) injects into C[x,y,z] and is free of rank three over R3. Its fraction field is the original L. In particular the relations in (C1) are the ENTIRE defining ideal, not just necessary equations.

The same identities give

    y=-(b+3v)/2.                                     (C6)

Thus even integrality of a source coordinate occurs on this original higher-dimensional negative example.

## 3. Smoothness everywhere, not a sampled smooth locus

Let f1,f2,f3 be the three defining equations in (C1), in coordinates (a,b,c,W,V). The row

    df1=(0,0,-V,2W-2,-c)

never vanishes at a point of X=Spec A: its vanishing would give V=c=0,W=1, contrary to f1=0.

If W!=2, the a-entry of df3 is 4-2W!=0, while the a-entry of df1 is zero. These two rows are independent. If W=2, the b-entry of df2 is 2, while that of df1 is zero; again two rows are independent.

A is an integral finite algebra over a three-dimensional polynomial ring, so every closed point has local dimension three. The presentation has five ambient coordinates. Rank at least two of its Jacobian therefore makes the Zariski tangent space at most three-dimensional, hence exactly three-dimensional. Every local ring at a closed point is regular. The nonsmooth locus is closed for this finite-type complex scheme, so it is empty. Thus X is smooth and A is normal.

Every element of A is integral over R3. Conversely an element of L integral over R3 is integral over A (the same monic equation has coefficients in A), and belongs to A by normality. This proves that (C1) is the FULL integral closure, not merely a finite order.

## 4. Trace pairing and discriminant

Multiplication by W and V on the ordered basis (1,W,V) is given by columns in

    MW=[[0,0,2ac],[1,2,-b],[0,c,0]],
    MV=[[0,2ac,-4a],[0,-b,2a],[1,0,-b]].

They commute and obey all three identities (C5). Taking traces of products gives the Gram matrix

    T=[[3,2,-2b],
       [2,4-2bc,6ac-2b],
       [-2b,6ac-2b,2b^2-8a]].                         (C7)

Its determinant is exactly (C2). The finite locally free discriminant criterion (Stacks 0BJF) therefore detects a nonempty branch locus. This use of trace is on A, not automatically on every polynomial in C[x,y,z]. The trace-zero summand has rank two; it is not a boundary-supported torsion module.

## 5. An explicit pole in the actual lifted derivation

On c!=0, set t=W/c. Eliminating a and V identifies

    A[c^-1]=C[b,c,c^-1,t],
    a=(ct^3-2t^2+bt)/2.

The unique field derivation lifting partial_a satisfies

    D_a(t)=2/(3ct^2-4t+b),
    D_a(W)=2c/(3ct^2-4t+b)
            =2c^2/(3W^2-4W+bc).                      (C8)

At (a,b,c,W,V)=(0,0,1,0,0), or (b,c,t)=(0,1,0), the denominator vanishes and the numerator is a unit. The denominator is a genuine prime local parameter: in the polynomial chart it has b-derivative one. Hence (C8) has valuation -1 along that divisor. It cannot be a regular element of A. The point is smooth by Section 3.

On the source chart, (C3) reads x=2/g'(t). Thus this ramification point is a removed boundary point, not a failure of the original Keller condition on the affine source. The lifted derivation has polynomial coefficients on the ORIGINAL source, since its Jacobian inverse is polynomial, but does not preserve the finite normalization.

## 6. Scope and the exact failed implication

This theorem refutes

    normal/CM finite normalization + finite flatness,
    even SMOOTH normalization + GLOBAL FREE basis,
        ==> regular lifted coordinate derivations / no branch / degree one.

Normal surfaces are automatically CM, but this three-dimensional normalization is CM too. Therefore that fact alone is not the missing plane-specific step. Smoothness also does not repair it.

The conditional trace-discriminant consumer survives: if BOTH lifted target-coordinate derivations preserve the actual finite normalization of a plane Keller map, the discriminant ideal is differential-stable, hence a unit, and the resulting finite-etale covering is trivial. This theorem pinpoints the failed premise, rather than invalidating that consumer.

Imported source for the map and its attribution: Gao, arXiv:2608.00222v1, Section 3.4 and Appendix A.1, https://arxiv.org/html/2608.00222v1 . The determinant, collisions, field identities, multiplication table and trace matrix have been recomputed here. Smoothness and full normalization are the arguments above, not consequences of a finite experiment. No independent mathematical reviewer or formal kernel has run.
