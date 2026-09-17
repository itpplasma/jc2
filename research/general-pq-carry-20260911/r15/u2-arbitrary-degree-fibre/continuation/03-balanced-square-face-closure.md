# Complete balanced square-face closure, including every lower row

Status: AUTHOR-PROOF, independent review pending. This resolves the entire balanced weight-(1,-1) square-face family, not only its polynomial-subring part. Arbitrary coefficient degrees and arbitrary polynomial mate degree are allowed. Unrestricted JC2 remains OPEN.

## Theorem SQ

Let L,M in C[z], R in C[x,z], with L(0)!=0 and deg L>=1. Then the original polynomial

    P(x,y)=y^2 L(xy)^2+y M(xy)+R(x,xy)               (1)

has NO polynomial mate Q with J(P,Q)=kappa!=0.

There is no divisibility assumption on M, no degree cap on R, and no simple-root assumption on L. The proof exhausts the divisible and nondivisible lower-row cases separately.

## 1. Exact original-field encoding

Put z=xy, T(z)=zL(z), B(z)=zM(z). On x!=0,

    P=T(z)^2/x^2+B(z)/x+R(x,z).

For the actual generic fibre p=P, define

    F(x,z,p)=T(z)^2+x B(z)+x^2(R(x,z)-p).            (2)

The identity F(x,xy,p)=x^2(P(x,y)-p) is polynomial. Differentiation at fixed x gives exactly

    P_y=F_z/x.                                      (3)

No rational coordinate substitution is being used as a polynomial source automorphism.

## 2. Divisible lower row: actual global extension

If T divides B, write B=T C. In the surface uv=T(z) of note 01,

    Pbar=v^2+v C(z)+R(u,z).

Its pullback by u=x,z=xy,v=yL(xy) is precisely (1). On every missing component E_alpha, alpha a nonzero root of L, the restriction is

    v^2+C(alpha)v+R(0,alpha).

It has degree two and is nonconstant, without any generic-coefficient qualification. Note 01 proves that an actual polynomial mate would extend across all these missing components. The explicit normalized global bracket-annihilator then contradicts bracket kappa. This handles the entire divisible case and every mixed row of R.

## 3. Nondivisible lower row: a produced simple boundary branch

If T does not divide B, choose a root alpha of T such that

    ell=ord_alpha T>ord_alpha B=h>=0.

The root is necessarily NONZERO: T has a simple zero at 0 because L(0)!=0, and B=zM is divisible by z. Write

    T=(z-alpha)^ell U(z), B=(z-alpha)^h V(z),
    U(alpha)V(alpha)!=0,
    e=2ell-h.

Substitute x=tau^e, z=alpha+tau Z in the literal equation (2), and divide by tau^(2ell). The result G(tau,Z,p) is polynomial: the remaining R-p term has factor tau^(2ell-2h), with positive exponent. Its initial equation is

    G(0,Z,p)=Z^h*(U(alpha)^2 Z^e+V(alpha)).           (4)

Choose any nonzero root Z0 of the second factor. It is simple:

    G_Z(0,Z0,p)=e U(alpha)^2 Z0^(2ell-1)!=0.          (5)

This derivative is a nonzero COMPLEX CONSTANT, independent of p. The implicit coefficient recursion consequently gives

    Z(tau,p) in C[p][[tau]], Z(0,p)=Z0.              (6)

For each fixed complex p, this is the Taylor expansion of the convergent implicit branch. The algebraic recursion and analytic realization are both used; a merely formal auxiliary branch is not being promoted to an original-source curve.

On that branch,

    x=tau^e, y=(alpha+tau Z(tau,p))/tau^e.

Thus y diverges and P stays exactly p. In particular it is an ACTUAL escaping branch in the original affine plane.

## 4. Exact different order and original polynomial primitive

Differentiate G with respect to Z. Formulae (2), (4), (5) give

    ord_tau F_z=2ell-1,
    ord_tau P_y=h-1,
    ord_tau(dx/P_y)=e-1-(h-1)=2(ell-h)>=2.           (7)

The leading coefficient is nonzero by (5). These orders are derived directly; x is not assumed to be a uniformizer and no guessed ramification identity is used.

The whole original Keller equation gives dQ=-kappa dx/P_y on this branch. By (7), this differential is regular. Since Q is an ACTUAL polynomial, substitution gives a Laurent series in C[p]((tau)) with a finite principal part. A negative term of Q would differentiate to a nonzero negative term, which cannot occur. Therefore

    Q(tau,p)=q0(p)+higher tau terms, q0 in C[p].      (8)

Polynomiality of q0 uses (6) and finite original monomial support: every coefficient needed for the constant Laurent term is a polynomial in p. A primitive in an unspecified algebraic extension would not supply (8).

For every complex p0 the convergent same branch produces original points tending to infinity with (P,Q) tending to (p0,q0(p0)). Hence the entire closed graph

    Gamma={(p,q0(p)):p in C}

lies in the ACTUAL nonproper-value set of the polynomial map (P,Q). The graph is isomorphic to A1. Since a dominant generically finite polynomial plane map has either empty or curve-valued nonproper set, Gamma is an irreducible component, not merely a nonclosed parametrized subset.

## 5. Exact external contradiction

Nguyen Van Chau, 'Plane Jacobian conjecture for simple polynomials', arXiv:0711.3894v1, Theorem 4, PDF page 3: a polynomial map C^2 -> C^2 whose nonproper-value set has an irreducible component isomorphic to C has a critical point. The nonproper-set setup is on PDF page 2. The statement was read in the primary PDF and visually checked at Theorem 4. The paper references the author's 2007 Acta Math. Vietnam. proof.

Exact application: (P,Q) is polynomial and has everywhere nonzero Jacobian; section 4 constructs the closed graph component of its own nonproper set. Theorem 4 contradicts that Jacobian. No 'simple polynomial', generic-rational-fibre, or one-place-at-infinity hypothesis is imported into this application. The cited theorem is an explicit external dependency, not a new theorem of this packet.

Sections 2 and 3-5 exhaust all M. This proves SQ.

## 6. What has, and has not, been removed

For weights wt(x)=1, wt(y)=-1, (1) has lowest row S^2 with S=yL(xy), and its only possible strictly intermediate negative row is yM(xy). Thus SQ closes ALL its lower rows, including those not lying in C[x,S] or in the global surface ring. The formerly missing step 'square root S is not a coordinate, so source descent is illegal' is bypassed here: S is never used as a source coordinate.

This is not an arbitrary-weight theorem. Nor does it cover a lowest cube or arbitrary higher power. A cubic balance can have a repeated initial root instead of (5); note 04 exhibits and attacks one such genuine family. There is no proof that every hypothetical Keller nonautomorphism can be legally transformed to (1).

## 7. Executed evidence and falsifiers

scripts/check_square_face.py passed 381 exact assertions under Python 3.13.5 / SymPy 1.14.0. It checks all (ell,h) with 1<=ell<=8 and 0<=h<ell, using independent native P_y computations, full polynomial blowups, implicit coefficient recursion through the first parameter terms, original monomial constant terms, and the saturated surface expression. It also retains a repeated cubic control and a separate critical-point certificate for its affine-perturbation family.

SHA256 of executed script: 2b8d79a87a5cb9fc079be315931e3a1baafb0680ec4cc2a3ff90ecf4348f3942.

Finite checks are regression evidence, not the all-degree proof or a verification of the external theorem. L constant is deliberately excluded: P=y^2+x,Q=y is a legitimate automorphism. Arbitrary mixed coefficients and repeated nonzero L roots are not excluded from the theorem.
