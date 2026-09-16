# New cross-lane continuation: cubic generic-fibre obstruction, including arbitrary native mates

Status: AUTHOR-PROOF, independent review pending. This was derived after the initial terminal-assembly checkpoint by combining the actual Poisson decoder with U2's depressed-cubic/discriminant viewpoint. It goes beyond the affine-r sector into genuine wr mixing. No unrestricted JC2 claim is made.

## 1. Exact theorem

Let n>=2, a in C*, and b,c,d in C[q]. Suppose

    b(0)!=0 and a+b(0)!=0.                              (C0)

Then

    F=a*w*r+b(q)*r+c(q)*w+d(q) in B_n                   (C1)

has NO RATIONAL Poisson mate: {F,G}=1 has no solution even in Frac(B_n)=C(q,w).

There is no bound on deg b, deg c, deg d or on the support of a prospective mate. The constant nonzero a and the two distinct-root conditions (C0) are essential hypotheses of this proof, not normalizations of arbitrary coefficients.

Moreover, under the actual R14 native map phi_n, the original polynomial

    P(x,y)=F(phi_n(x,y))/n                              (C2)

has NO rational Jacobian mate Q in C(x,y), hence no polynomial mate of any degree. The conclusion about native Q does NOT assume Q descends from B_n.

## 2. Original generic-fibre dictionary, including the unit differential

Put p=F and K=C(p). In the actual original field C(q,w), the generic fibre is

    H(q,w,p)=w(w-1)(a*w+b(q))
                 +q^n(c(q)*w+d(q)-p)=0.                (C3)

This is q^n(F-p)=0, with no new algebraic source field. A putative rational mate would satisfy

    dG=-dq/H_w                                         (C4)

at fixed p: on q!=0 the Poisson tensor is q^n partial_q wedge partial_w, and H_w=q^n F_w. Thus the unit source is retained literally.

Divide H by the nonzero CONSTANT a and remove its quadratic w term by a polynomial shift w=z-B(q)/3. The equation becomes

    f=z^3+s(q)z+b0(q)-(p/a)q^n=0,                      (C5)

where s,b0 are in C[q]. This is a legal polynomial shift; it is not division by a variable leading coefficient. The differential dq/H_w is (1/a)dq/f_z. The coefficient of p in the constant term of (C5) must not be dropped.

## 3. Regularity at every finite q-place

On q!=0, the generic F-fibre is smooth. One may verify generic smoothness here without assuming a mate: on each irreducible component of the critical locus of F, its differential vanishes, so its restriction is constant in characteristic zero. There are only finitely many such components and therefore finitely many critical values; the transcendental generic value p is not one of them.

At q=0, condition (C0) says

    H(0,w,p)=w(w-1)(a*w+b(0))

has THREE distinct roots. Hence the affine cubic (C3) is also smooth at every point over q=0, including the extra branch w=-b(0)/a which is not an original q=0 component of S_n.

The differential dq/H_w is regular and nonzero on this smooth affine curve: where H_w vanishes use -dw/H_q instead. Since (C5) is monic in z, this affine curve is finite over the q-line. Thus after normalization and projective completion, the only remaining places to check lie over q=infinity. No missing finite-q place is simply ignored.

## 4. All infinity branches: the nondegenerate cases

Work over an algebraic closure of K. Let

    S=deg_q s, B=deg_q(b0-(p/a)q^n),
    Delta=4s^3+27(b0-(p/a)q^n)^2.

Use S=-infinity if s=0. Since p is transcendental and b0 is independent of p,

    B>=n>=2.                                          (C6)

At a branch over infinity write q=t^-e after absorbing the unit in a local parameter; every root z is a Laurent series in a common ramified parameter. If f_z has leading q-exponent E, then

    ord_t(dq/f_z)=e(E-1)-1.                            (C7)

As eE is an integer, E>1 implies that this order is nonnegative.

If 2B>3S, the three roots have leading size q^(B/3), with three distinct leading cube roots. Therefore E=2B/3>=4/3>1.

If 3S>2B, two roots have size q^(S/2) and leading coefficients solving z^2+s=0; the third has leading term -(b0-(p/a)q^n)/s. At ALL three roots f_z has size q^S. Here S>=2 by (C6), so E=S>1.

If 3S=2B, write S=2k, B=3k, k>=1. If the leading cubic has three distinct roots, E=2k>1 at each root.

These are direct dominant-term calculations in the monic cubic. No infinite Laurent series is being identified with a polynomial merely because its leading order is known.

## 5. The degenerate leading cubic: the p-term repairs the last bound

The sole remaining case is S=2k, B=3k and cancellation of the degree-6k coefficient of Delta. If B=n, the leading coefficient of the constant term of f depends nontrivially on p, whereas the leading coefficient of s does not. The degree-6k coefficient therefore cannot vanish in C(p). Consequently the degenerate case necessarily has

    B=deg b0=3k>n.                                    (C8)

Expand the WHOLE discriminant:

    Delta=4s^3+27b0^2-(54p/a)b0*q^n+(27p^2/a^2)q^(2n).

The coefficient of p has degree 3k+n and is nonzero. It cannot cancel with the p-independent or p-squared coefficients. Hence

    D=deg_q Delta>=3k+n.                               (C9)

The leading depressed cubic has one simple root and one double root; a triple leading root would require the nonzero leading coefficient of s to vanish. At the simple branch f_z has exponent 2k. The two roots in the double cluster have a separation of some exponent lambda<k; their distance to the simple root has exponent k. Thus each double-cluster derivative has exponent E=k+lambda.

The discriminant is the product of the three derivative values up to sign, or equivalently the product of squared root differences. Leading orders in that PRODUCT cannot cancel, so

    D=2k+2E,
    E=(D-2k)/2 >= (k+n)/2 >=3/2>1.                    (C10)

Equation (C7) now proves regularity at every remaining infinity branch. This is the decisive use of the parameter term p*q^n. A scalar leading-multiplier assertion copied from rank two would not give (C9)-(C10).

## 6. Complete-fibre contradiction

The differential dq/H_w is nonzero and regular on the ENTIRE smooth projective normalization of the generic fibre, by sections 3-5. If it were dG for a rational function G, any pole of G would create a pole of dG of order one higher in characteristic zero. Thus G would have no poles anywhere on the complete curve and would be constant, making dG=0. This contradicts (C4).

This argument can be made on any geometric component; no additional geometric-connectedness assumption is needed to turn a nonzero differential into zero. It proves the no-rational-mate assertion in (C1), not just nonexistence in a chosen finite polynomial lattice.

## 7. Transfer to arbitrary ORIGINAL native mates, not only descended G

Let L=C(x,y) and K0=phi_n^*Frac(B_n), a finite separable extension L/K0 of degree n. The actual decoder identities imply that for P=F(phi_n)/n, the native derivation

    D_P=J_xy(P,-)

restricts on K0 to phi_n^*X_F. Suppose an arbitrary rational native Q satisfied D_P(Q)=1. Derivations commute with field trace in a finite separable characteristic-zero extension: extend the derivation uniquely to an algebraic closure and express the trace as the sum over embeddings. It follows that

    D_P((1/n)Tr_(L/K0)(Q))=1.

The normalized trace would be a rational Poisson mate of F in K0, contrary to section 6. This proves (C2) for arbitrary Q, with no polynomial descent assumption on the trace.

Equivalently, on complete generic fibres a finite separable pullback of the nonzero holomorphic differential remains nonzero and holomorphic, so it cannot acquire a rational primitive on the cover. The trace proof records the exact field and normalization needed for the native decoder.

## 8. Concrete original-plane member

For n=2, a=1, b=1, c=d=0, take F=(w+1)r. With D=1+x^2 y, the native polynomial is

    P=((D^4-1)/(2x^2))
     =2y+3x^2 y^2+2x^4 y^3+(1/2)x^6 y^4.

The quotient notation has been expanded as an actual polynomial. This P has no rational Jacobian mate by section 7, with no bound on Q. It is a submersion rather than a critical-point example: P_y=2D^3, and at D=0 one has x!=0 and P_x=1/x^3!=0. This distinguishes the new complete-fibre obstruction from the critical-ideal exclusions in note 09.

## 9. Hostile controls and remaining strata

The q=0 simple-root guard cannot be dropped from the holomorphic-differential argument. In the ACTUAL surface B_3,

    F=w*r, G=-q/w

satisfy {F,G}=1 in the rational field, while the cleared cubic has a repeated root at q=0. In B_2 the analogous exact rational pair is

    F=w^2*r, G=-q/w^2.

Both G have genuine boundary poles and are not polynomial mates; they do not contradict X1's weight-halfspace theorem. They show exactly how a finite-q pole restores a rational primitive once the present guard is removed.

The theorem does not cover b(0)=0, b(0)=-a, a variable leading coefficient a(q), or chart degree at least four. Those cases cannot be dismissed by treating a(q) as a unit or by forgetting the additional finite places. U2's constant-leading cubic Keller classification is a different theorem: (C5) is a generic F-fibre equation with p*q^n in it, not a claim that f itself is a Keller component with an independent constant level parameter.

## 10. Evidence

check_cubic_transfer.py passes 545 exact assertions: the literal ring/field dictionary, depressed cubic, full discriminant coefficients including the p-term, deliberately degenerate leading discriminants, the strict branch-order bounds, and the two actual rational-mate controls. An initial off-fibre comparison oracle had the wrong sign on its multiple of F-p; that assertion failed, the sign was corrected, and the executed suite then passed. The on-fibre formula (C4) is unchanged by that correction.

These are finite calibrations of the symbolic proof above. Independent review, a formal proof, and a theorem covering all remaining degenerate cubic or higher-degree states are not claimed. The unrestricted terminal verdict remains OPEN, but this is an additional completed unbounded original-source exclusion beyond the earlier assembly checkpoint.
