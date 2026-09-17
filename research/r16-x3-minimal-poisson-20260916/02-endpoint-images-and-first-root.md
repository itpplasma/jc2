# R16-X3: endpoint images force the first viable (-4,-6) root

Status: AUTHOR-PROOF, independent review pending. External input: Nguyen Van Chau, arXiv:0711.3894v1, Theorem 4, printed p.3. The primary PDF and its page image were checked during this run.

## 1. Every coordinate has degree at least two on BOTH q=0 lines

Let L_sigma={q=0,w=sigma}, sigma=0,1, with coordinate r. If F,G in B2 have nonzero constant bracket, then

    deg_r(F|L_sigma)>=2, deg_r(G|L_sigma)>=2.        (10)

These restrictions are actual polynomials in r, not a quotient Poisson bracket.

First, each restriction (F,G)|L_sigma is an immersion: the symplectic form on the smooth surface is nondegenerate and dF wedge dG=kappa*omega, so its derivative cannot kill the nonzero tangent vector to L_sigma.

Second, the whole image of EACH of these lines lies in the nonproper-value set of a literal polynomial-plane Keller map. For sigma=1 use R14-X2's decoder

    D=1+x^2 y, q=xD, w=D^2, r=2y+x^2 y^2.

Its three Jacobians are 2q^2, 2(2w-1), and 4qr; hence composition with (F,G) has Jacobian 2kappa. For any fixed rho take

    x=t, D=-sqrt(1+rho*t^2), y=(D-1)/t^2.

As t tends to zero, y tends to infinity, whereas (q,w,r) tends to (0,1,rho). For sigma=0 compose the decoder with the polynomial anti-Poisson involution (q,w,r)->(q,1-w,r). Its composed Jacobian is -2kappa, still nonzero. This realizes the other line in the nonproper set of its own original-plane map; the two decoders need not be the same map.

If F|L_sigma has degree one, the line image is the closed graph of a polynomial over that affine-linear coordinate, hence isomorphic to A1. If F is constant there, immersion forces (G|L_sigma)' to have no zeros, so G|L_sigma is affine-linear and the image is again a closed affine line. In either case it is a component of the nonproper-value curve of the appropriate decoder. Chau's Theorem 4 says that a polynomial plane map with such a component has a singular point, contradicting the nonzero constant Jacobian. Interchanging F and G proves (10).

The external result is applied only after constructing actual escaping plane points. No assertion that a raw leading pair parametrizes a nonproper component is used.

## 2. Shallow negative support is excluded without a mate-degree bound

For H=sum_i q^i H_i(w), membership gives

    H|L_sigma=sum_(j>=0) r^j [H_-2j/T^j](sigma).    (11)

Positive weights vanish at q=0. Negative odd weights leave a factor q and also vanish. Thus if minwt(H)=-a, its restriction degree is at most floor(a/2). Equations (10)-(11) imply

    -minwt(F)>=4, -minwt(G)>=4.                    (12)

This is an all-angular-degree and all-mate-degree theorem, not the previously excluded chart-degree<=2 family. Combined with note 01 it removes all coprime negative extrema. Equal minima (-4,-4) are removed by subtracting the scalar multiple of F that cancels G's lowest term, since the new coordinate would have negative depth at most three. With first depth four, the first remaining distinct depth is therefore six, not five.

## 3. Complete first-root classification at minima (-4,-6)

Assume the actual minimum weights are (-4,-6). By the lowest row, after nonzero scalar rescalings,

    F_-4=h^2, G_-6=h^3, T|h.

Equation (10) implies that the coefficient of r^2 in F on each L_sigma is nonzero. By (11) this coefficient is (h/T)^2(sigma). Therefore

    ord_0 h=ord_1 h=1.                             (13)

The general Kummer equation in note 01 is now

    2 h v'-h'v=2h,
    deg h=2 deg v,
    v'(0)=v'(1)=2.                                (14)

Degree four is impossible: v=A T would give opposite derivatives at 0 and 1. Odd degree h is impossible by the degree identity. Thus deg h>=6.

At degree SIX the root is completely forced, up to a nonzero constant:

    h=c T(2w-1)^4, v=2 T(2w-1).                   (15)

Proof. v has degree three and is squarefree. Its two marked roots are 0 and 1; write v=A T(w-alpha). All roots of h must be roots of v, and (13) leaves multiplicity four at the third root. The two derivative conditions give A*alpha=2=A*(1-alpha), hence alpha=1/2 and A=4. The derivative at alpha is -1, exactly 2/(2-4). Direct substitution verifies (14). Conversely (15) satisfies this necessary equation but has not been completed to F,G.

This is not a search cutoff: every h of degree below six is excluded for the named minima, with every intervening coefficient and both positive ends unrestricted. Higher angular degrees are not excluded. In particular (15) is a NONCLOSURE CONTROL, not a counterexample.

## 4. A further forced negative row at this first root

Return to the top-normalized (2,3) prefix of the one-shot packet and retain arbitrary polynomials at all intervening weights. Put h=T(2w-1)^4 and write

    F_-4=t h^2, G_-6=u h^3, t*u!=0,
    F_-3=D3, F_-2=D2, F_-1=D1.

The bottom equations first force, for a constant L,

    G_-5=3u*h*D3/(2t),
    G_-4=3u*h*D2/(2t)+3u*D3^2/(8t^2*h)+L*h^2,
    G_-3=3u*h*D1/(2t)+3u*D3*D2/(4t^2*h)
             -u*D3^3/(16t^3*h^3)+(L/t)*D3.        (16)

The homogeneous ambiguities at weights -5 and -3 would be constants times h^(5/2), h^(3/2); h has simple endpoint roots, so these are not rational and cannot occur. The weight -4 homogeneous ambiguity is precisely L*h^2. Direct substitution checks all three rows, or they follow by expanding the constant-coefficient terms F^(3/2) and F at the lower end.

At alpha=1/2, polynomiality of G_-4 forces ord_alpha(D3)>=2. If this order were two or three, in G_-3 the term D3^3/h^3 would have pole order six or three, strictly larger than any other displayed term; cancellation is impossible. Hence ord_alpha(D3)>=4. The original guard T^2|D3 then gives

    D3=h*T*c(w), c(w) in C[w].                    (17)

This coefficient divisibility is forced, not an arbitrary support choice. With (17), every expression (16) is polynomial and has its required T-divisibility. It still does not solve the intervening rows.

## 5. Remaining exact system

The companion script constructs actual F and G with maximal weights (2,3), minimum weights (-4,-6), root (15), and divisibility (17). It uses arbitrary polynomial coefficient functions, not a cap on w-degree. The high prefix and the bottom rows are built in and checked. The remaining eight weight equations are exactly weights -5 through 2, including the inhomogeneous source at 0. They remain nonlinear equations for one genuine pair.

All-coprime POSITIVE-weight incompatibility is NOT proved. No claim of terminal weighted Jung descent, universal coverage of arbitrary plane pairs, or unrestricted JC2 follows from this packet.

Reference: Nguyen Van Chau, 'Plane Jacobian conjecture for simple polynomials', arXiv:0711.3894v1 (2007), Theorem 4, printed page 3; https://arxiv.org/pdf/0711.3894. This is the only external geometric theorem used above.
