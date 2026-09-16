# A polynomial Poisson lift of the rational plane family

Date: 2026-09-16. This is an exact bridge between the attached other-agent principal-part examples and generalized Danielewski surfaces. The map constructed here is polynomial and etale, but its target is a surface with three coordinates and a relation, NOT the polynomial plane. No JC2 counterexample or unrestricted proof is claimed.

## 1. The construction for arbitrary k,d>=2

Put

    f(z)=1+z^d,
    H(z)=integral_0^z f(s)^(k-1) ds,
    c=product_(j=1)^(k-1) (dj)/(dj+1),
    p(W)=W(W^d+c^d).

All coefficients lie in Q and c!=0. Define

    C(z)=p(H(z))/(z f(z)^k).                             (1)

Then C is a polynomial of degree d^2(k-1), with

    C(0)=c^d, C(zeta)=c^d/k whenever zeta^d=-1.           (2)

For z=x^k y define the literal polynomial map

    phi_(k,d): A^2 -> S_(k,p)={q^k r=p(w)}
    q=x f(z), w=H(z), r=y C(z).                         (3)

Its exact identities are

    q^k r=p(w),
    J(q,w)=q^k,
    J(q,r)=p'(w),
    J(w,r)=k q^(k-1) r.                                (4)

Thus (3) is an etale Poisson morphism for the bracket

    {q,w}=q^k, {q,r}=p'(w), {w,r}=k q^(k-1)r.

It has field degree d(k-1)+1 and an explicit fibre of that many distinct points.

## 2. Proof of polynomiality and the identities

For zeta^d=-1, substituting z=zeta*s gives

    H(zeta)=zeta*integral_0^1 (1-s^d)^(k-1) ds=c*zeta.

The integral equals the displayed product c by integration by parts, or the beta integral recurrence. Since H'=f^(k-1), H(z)-H(zeta) has a zero of order k at every zeta. The polynomial p is square-free: p'(0)=c^d, and at a nonzero root alpha its derivative is -d*c^d. In particular p(H(z)) is divisible by f(z)^k. It also has a zero at z=0, where f is nonzero. This proves C in Q[z]. Subtracting degrees gives deg C=d^2(k-1).

At z=0, H'(0)=1, proving C(0)=c^d. At zeta,

    H(z)-H(zeta)
      =f'(zeta)^(k-1)*(z-zeta)^k/k+O((z-zeta)^(k+1)).

Since zeta*f'(zeta)=-d and p'(c*zeta)=-d*c^d, taking the quotient in (1) gives C(zeta)=c^d/k. This proves (2).

The surface relation follows from z=x^k y:

    q^k r=z f(z)^k C(z)=p(H(z)).

Also J(x,z)=x^k, so

    J(q,w)=x^k f(z) H'(z)=x^k f(z)^k=q^k.

A direct calculation gives

    J(q,r)=f(C+zC')+kz f'C
           =(z f^k C)'/f^(k-1)=p'(H).

Likewise

    J(w,r)=k x^(k-1)y C H'=k q^(k-1)r.

These computations are polynomial identities. The displayed rational simplification on the dense set f!=0 proves the same identities everywhere, since both sides are polynomials.

The surface S_(k,p) is smooth: if q=0, w is a simple root of p; if q!=0, the partial derivative of its defining equation with respect to r is nonzero. Where q!=0, (q,w) are surface coordinates and their pullback determinant is q^k!=0. Where q=0, (q,r) are local surface coordinates and their pullback determinant is p'(w)!=0. Therefore phi is etale at every source point.

## 3. Exact field degree and collision

Writing P=q=x f(z), one has

    C(x,y)=C(P,z),
    x=P/f(z), y=z f(z)^k/P^k.

The target fraction field is C(q,w)=C(P,H(z)). Since H has degree

    M=d(k-1)+1,

and P,z are algebraically independent, the degree of the field extension is M.

The roots s of H are all simple: H'=f^(k-1), while H(zeta)=c*zeta!=0 at every root of f. None of the M roots of H is a root of f. For each such root define the exact algebraic point

    a_s=(1/f(s), s f(s)^k).

Then z(a_s)=s, and (3) sends every a_s to (1,0,0). Distinct s give distinct source points because z recovers s. This certifies an M-fold collision without numerical root approximations.

For k=d=2 all coordinates are particularly small:

    q=x+x^5 y^2,
    w=x^2 y+(1/3)x^6 y^3,
    r=y(x^4 y^2+3)(x^4 y^2+4)/27,
    q^2 r=w(w^2+4/9).

The three distinct points

    (1,0), (-1/2,4 i sqrt(3)), (-1/2,-4 i sqrt(3))

all map to (1,0,0). The determinants are

    J(q,w)=q^2, J(q,r)=3w^2+4/9, J(w,r)=2qr.

In particular (q,w) is NOT a plane Keller pair: its Jacobian is q^2, not a nonzero constant.

## 4. Literal identification of the two obstruction modules

Let B=C[q,w,r]/(q^k r-p(w)), delta={q,-}, A=C[x,y], and D=J(P,-). The Poisson identities show that phi^* intertwines delta and D. It induces an isomorphism

    B/delta(B) --phi^*--> T(A/D(A))                      (5)

of C[P]-modules, where q acts as P and T denotes the torsion submodule. It is NOT asserted to identify B/delta(B) with the entire plane quotient A/D(A).

PROOF. The preceding full Danielewski cokernel theorem identifies B/delta(B) with the component principal-part module

    E_0^(d+1)/diagonal(E_0), E_0=C[P,P^(-1)]/C[P].

Indeed all its classes are torsion: after inverting q, delta=q^k partial_w has a primitive for every Laurent-polynomial input. The surface q=0 has d+1 components, with w=0 and w=c*zeta, zeta^d=-1, and every nonzero q fibre is an affine line.

For the source P, every fibre P=a!=0 is the irreducible curve with coordinate z and f(z) inverted, by the explicit inverse formulas in section 3. The zero fibre consists of precisely the disjoint components

    L_0={x=0}, C_zeta={x^k y=zeta}, zeta^d=-1.

The universal plane torsion theorem in 04-universal-plane-torsion-module.md therefore identifies T(A/D(A)) with the same component principal-part module E_0^(d+1)/diagonal(E_0).

Under phi, L_0 maps to the surface component w=0 by r=c^d y. Each C_zeta maps dominantly to w=c*zeta by

    r=(c^d/k)y=c^d*zeta/(k*x^k).

The transverse parameter q pulls back to P, with simple vanishing on each source component. Therefore pullback preserves every constant coefficient of every component principal part, with a bijection of the d+1 component labels. Modulo common diagonal parts, the induced map is the identity of the displayed module. This proves (5). QED.

The surface rational primitive w/q^k of 1 pulls back to exactly

    R=H(z)/P^k,

the rational primitive in the attached other-agent family. Its principal parts are zero on L_0 and c*zeta/P^k on C_zeta. In either module the annihilator of [1] is exactly (P^k). Thus these are literally corresponding obstruction classes, not simply two uses of the word 'boundary'.

## 5. Counterexample consequence and unresolved condition

If F,G in B satisfy {F,G}=1, then

    F o phi_(k,d), G o phi_(k,d)

are literal characteristic-zero polynomials on A^2 with Jacobian 1 and the collision in section 3. No scale correction is needed in this lift. Such a pair would be a terminal JC2 counterexample.

No such F,G is supplied or proved to exist here. Conversely, excluding every Darboux pair on this family of surfaces would exclude these producers, but would not by itself prove unrestricted JC2; coverage of arbitrary hypothetical plane counterexamples has not been proved.

The theorem of the attached packet forbidding polynomial clearing by dominant polynomial precomposition is not contradicted: the target here is S_(k,p), not A^2, and the rational slice w/q^k is still nonpolynomial after pullback.

## Exact replay

verify_polynomial_lift.py checks all three Jacobian identities and the relation after literal polynomial expansion for k,d=2,...,5, including the exact divisibilities in sections 1-2. It independently checks the three displayed algebraic collision points for k=d=2. The output is PASS for 16 parameter cases and three explicit collision points. The arbitrary-parameter assertions and module isomorphism are established by the proofs above, not by those finite tests.
