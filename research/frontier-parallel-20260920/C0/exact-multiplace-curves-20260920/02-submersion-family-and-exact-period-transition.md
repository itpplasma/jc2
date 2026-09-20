# An exact high-genus fibre inside a whole-plane polynomial submersion

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.** Authoring route: GPT-6 Astra Pro. Novelty unresolved. No repository gate, independent review or Lean run is claimed.

Input and freshly resolved pre-write main: `36cba00efc3ce13de5df369eb338356cb08756b5`. Packet 01 was remotely read back at blob `8f470d80bc25b26d488eb2459e3555bc5f0ed683`. This file stays inside the original C0 scope. It does not assume an open E implication, a polynomial mate, or a source-to-ansatz theorem.

## 1. Exact strengthened control

Keep an ODD integer m>=3 and the literal plane polynomial of packet 01:

    F=x^(m+2)(x^2-1)^(m-1)y^m.

Define a DIFFERENT polynomial on the same WHOLE plane:

    P=x(F-1)=x^(m+3)(x^2-1)^(m-1)y^m-x.                  (1)

**Theorem SC.**

(a) P has NO affine critical point, with the explicit polynomial Bezout certificate in Section 2.

(b) The fibre P=0 is the disjoint union of the line x=0 and the smooth irreducible curve F=1 from packet 01. Its high-genus component has g=(m-1)/2, s=m+3, and x dy=d[xy(m+2-mx^2)/2]. Thus every component of this special fibre has zero complete Liouville class.

(c) P has exactly three reducible fibres, at t=0,+1,-1. Every fibre is smooth. For every t outside those three values, P=t is irreducible, has positive genus, and its complete class [x dy] is NONZERO. The latter has an all-degree rational-ODE obstruction, not merely a nonzero numerical period.

(d) Consequently P has no polynomial constant-Jacobian mate. The obstruction is seen in its other actual fibres, even though its zero fibre passes every puncture-residue and period test.

This proves that submersion of a WHOLE-plane polynomial plus the exactness condition on a selected positive-genus fibre component is insufficient. The condition that EVERY component of EVERY fibre of a Keller coordinate has Ob=0 remains stronger and is not refuted.

## 2. Full polynomial submersion certificate

Put

    B_m(x)=(3m+1)x^2-(m+3),
    C_m=x^(m+2)(x^2-1)^(m-2)y^m B_m(x),
    R_m=(1/m)x^(m+1)(x^2-1)^(m-3)y^(m+1)B_m(x)^2.

All are polynomials for m>=3. Direct differentiation gives

    P_x+1=C_m,
    P_y=m x^(m+3)(x^2-1)^(m-1)y^(m-1),
    C_m^2=R_m P_y.

It follows that the following identity holds on ALL of A^2:

    1=R_m P_y-(P_x+2)P_x.                                (2)

In particular (P_x,P_y)=C[x,y], with no base deletion, Laurent coordinate change, or implicit exceptional point. Every closed P-fibre is therefore a smooth reduced affine curve.

## 3. All reducible fibres and their components

The special factorizations are

    P=x(F-1),
    P-1=(x+1)[x^(m+3)(x-1)^(m-1)(x+1)^(m-2)y^m-1],
    P+1=(x-1)[x^(m+3)(x-1)^(m-2)(x+1)^(m-1)y^m-1].     (3)

In each case the straight-line factor is disjoint from the other factor: substitution of its x-value into the bracket gives -1. The residual component of P=0 is irreducible by packet 01. For P=+1, the rational Kummer equation of the residual component has order -(m-1) at x=1; for P=-1 use x=-1. Coprimality of m and m-1 forces the field degree to be m, hence the displayed degree-m equation is irreducible. This valuation argument also applies when m is composite: an extension containing a root of order -(m-1)/m must have ramification index divisible by m.

For any fixed t not in {0,+1,-1}, the fibre has equation

    y^m=R_t(x),
    R_t(x)=(x+t)/[x^(m+3)(x^2-1)^(m-1)].                (4)

At x=-t this rational function has order one, so the same valuation argument forces degree m and irreducibility over C(x). The polynomial defining P-t has no factor in C[x], because its leading y-coefficient and constant coefficient x+t are coprime for these t. Gauss's lemma proves its irreducibility in C[x,y]. Thus (3) is the COMPLETE list of reducible fibres.

The point x=-t,y=0 on a fibre (4) is RETAINED. It is a ramification point of the auxiliary x-map, not an affine critical point of P. These two notions are not interchangeable.

## 4. Complete generic genus and punctures

Let d0=gcd(m,3). For t outside {0,+1,-1}, the orders of R_t on P^1_x are

    x=-t: 1,
    x=0: -(m+3),
    x=+1,-1: -(m-1) at each,
    x=infinity: 3m.                                     (5)

For a Kummer equation y^m=R, a place of order n has gcd(m,n) points above it, each of index m/gcd(m,n). This follows locally by extracting the unit root and factoring z^m-s^n after a finite coefficient extension; here constants are C. Its ramification contribution is m-gcd(m,n).

The complete ramification in (5) is therefore

    (m-1)+(m-d0)+2(m-1)=4m-3-d0.

Riemann--Hurwitz for the degree-m x-map gives

    2g_gen-2=-2m+(4m-3-d0),
    g_gen=m-(d0+1)/2 >=1.                               (6)

Exactly the d0 points above x=0, the two points above x=+/-1, and the m points above x=infinity are outside the original affine plane curve. At x=0 or +/-1, y has a pole. At infinity x has a pole. In contrast, the one point above x=-t has y=0 and finite x and belongs to the original affine fibre. Thus

    s_gen=m+d0+2,
    chi(P=t)=2-2g_gen-s_gen=1-3m.                        (7)

These are geometric counts on the normalization of the complete source curve; no source puncture is removed from the bookkeeping because its target value agrees with another's.

At t=+/-1 the residual component in (3) has finite Kummer exponents -(m+3), -(m-1), -(m-2), with the last two exchanged, and exponent 3m at infinity. Since m is odd, gcd(m,m-2)=1. Thus its genus is (m-d0)/2 and its puncture count is m+d0+2. Its Euler characteristic is -2m. Adding its disjoint line gives chi(P=+/-1)=1-2m. Packet 01 gives the same chi(P=0)=1-2m.

The full Euler check is consequently

    chi(A^2)=(1-3m)+3[(1-2m)-(1-3m)]=1.                (8)

This is a consistency check on this explicit example, not a claimed new general Euler constraint.

## 5. A complete rational-primitive obstruction on every other fibre

Fix t in C minus {0,+1,-1}. We prove that neither y dx nor x dy is exact on the fibre (4), even with a rational primitive in its function field. This is stronger than excluding a polynomial primitive of bounded degree.

The degree-m Kummer extension is cyclic, with automorphisms y -> zeta*y for m-th roots of unity. If a rational primitive G satisfied dG=y dx, project it onto the character on which y transforms. Differentiation commutes with these automorphisms. The projected primitive still differentiates to y dx and has the form

    G_1=v(x)y, v(x) in C(x).

The basis 1,y,...,y^(m-1) over C(x) makes this exhaustive, also for composite m. It follows that exactness would imply the rational differential equation

    v'(x)+b_t(x)v(x)=1,                                 (9)

where

    b_t=(1/m)R_t'/R_t
       =1/[m(x+t)]-(m+3)/(mx)
        -(m-1)/m*[1/(x-1)+1/(x+1)].                    (10)

We now exclude EVERY rational v.

At a finite point other than 0,+1,-1,-t, a pole of v would give an uncancelled higher pole in v'. At one of those four special points the residue of b_t is respectively

    -(m+3)/m, -(m-1)/m, -(m-1)/m, 1/m.

If v had a pole of order k>=1 there, its leading term in (9) would be multiplied by residue(b_t)-k. None of these four residues is a positive integer. The multiplier is nonzero, giving a pole on the left of (9), impossible. Therefore v has NO finite pole and is a polynomial.

Each residue in (10) is nonzero, so (9) also forces

    v(0)=v(1)=v(-1)=v(-t)=0.                            (11)

A nonzero v consequently has degree at least four. But at infinity

    b_t(x)=-3/x+O(x^(-2)).

For deg v=n>=4, the leading coefficient of v'+b_t v is (n-3) times the nonzero leading coefficient of v, at degree n-1. It cannot equal the constant 1. This contradiction excludes (9).

The resonance n=3 has NOT been discarded: four distinct roots in (11) exclude it. This is why the restrictions t!=0,+/-1 must be stated and their fibres handled separately rather than divided away silently.

Since d(xy)=x dy+y dx, nonexactness of y dx is equivalent to nonexactness of x dy. This proves Theorem SC(c) on every irreducible nonspecial fibre.

## 6. The other two residual special components also have nonzero class

For t=+/-1, equation (9) still describes a character-projected primitive on the residual irreducible component. The three finite pole residues are negative, so the same pole argument makes v polynomial and divisible by a(x)=x(x^2-1). Its degree is at most three by the infinity argument; hence v=k*a(x).

Directly from (10), after combining the coincident terms at x=-t,

    a'+b_(+1)*a=(3-x)/m,
    a'+b_(-1)*a=(3+x)/m.

No scalar k makes either expression equal to 1. Thus the residual components of P=+/-1 have nonzero Ob, while their straight-line companions have zero Ob. The zero fibre P=0 is the one fibre in this family on which EVERY component has Ob=0.

This explicit variation is not a failure of the reviewed Keller-fibre lemma. It shows that imposing that lemma on only one special fibre is insufficient even for a globally critical-point-free polynomial.

## 7. Why no polynomial mate can exist

If J(P,Q)=kappa in C* with Q polynomial, then the polynomial one-form

    Q dP+kappa x dy

would be closed on A^2 and hence have a polynomial primitive (coefficientwise polynomial integration proves this). On any component of any P-fibre, dP=0, so x dy would be exact. Section 5 disproves this on every t outside {0,+1,-1}. Therefore this P has no polynomial mate. No unproved Jacobian Conjecture or line-injectivity theorem is used in this deduction.

The same proof explains the missing source condition for the control: P is a genuine whole-plane submersion, but its complete fibre family does not satisfy the Keller period condition, and three fibres are reducible. Its generic affine ring also has nonconstant units coming from x and x+/-1 after base localization, unlike the all-irreducible reduced Keller source.

## 8. What is finished and what is not

The current PLAN B1 counter-curve task is answered in the negative by packet 01: smooth positive-genus multi-place plane curves with Ob=0 exist in every positive genus. This packet strengthens the control by placing that curve in a smooth fibre of a whole-plane polynomial submersion and computing the exact failure on the other fibres.

It does not exclude or produce a Keller map. A surviving period route must couple a curve to the ENTIRE polynomial family and the same polynomial mate, or impose a further source-forced restriction not met here. The two-place question and the constant-unit actual-source restriction are not settled by this family.

The only classical geometric input is the characteristic-zero Riemann--Hurwitz formula on the explicitly identified smooth projective curves, at the primary Stacks 0C1B scope recorded in packet 01. The Kummer local degree calculation and the all-degree rational-ODE proof are supplied above. A short exploratory SymPy 1.14.0 run verified the polynomial gradient certificate for m=3,5,7,9; it is author checking, not independent evidence or a substitute for the all-m proof.

Fresh Luna obligations: reconstruct (2) without localization; check all three disjoint factorizations and Kummer irreducibility, including m divisible by 3; retain x=-t as an affine point; verify every branch exponent and the Euler sum; audit the character projection and ALL rational pole cancellations in (9); check the degree-three resonance and t=+/-1 separately; and distinguish whole-plane submersion from a Keller pair.