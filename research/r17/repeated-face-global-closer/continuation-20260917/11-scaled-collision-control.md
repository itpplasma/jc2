# Native collision controls with gcd(u,v)>=3

Status: AUTHOR-PROOF for the all-index calculation and EXACT-COMPUTATION for finite replay. NEGATIVE-CONTROL, not a Keller counterexample. Recovered from the preceding local packet; the original nodal jets were preregistered in ../02a-collision-control-prediction.md. Independent review pending. Terminal: OPEN. Checker: verify_continuation.py, collision section.

## 1. Known arithmetic restriction, with literal adapter

Moskowicz, A variation on Magnus' theorem and its generalizations, arXiv:1810.08202v2, Theorem 2.6, printed page 5, supplies the following quoted sufficient condition: for positive leading-coefficient degrees and coincident normalized degree vectors, gcd(A,C) in {1,2} implies automorphy. The primary definitions, statement and proof were read, and the page was visually checked in the preceding continuation. No novelty is claimed.

For RNS put g=gcd(u,v). Her degrees are N=rv, R=sv and leading-coefficient x-degrees U0=ru,V0=su. Thus

    A=gcd(N,U0)=rg, C=gcd(R,V0)=sg,
    (N/A,U0/A)=(R/C,V0/C)=(v/g,u/g),
    gcd(A,C)=g.

All coordinates remain original polynomials; dividing degree integers is not a source transformation. Hence g=1 or 2 makes an RNS Keller pair an automorphism, contradicting its nondivisible ordinary degrees r(u+v),s(u+v). A genuine survivor requires g>=3. This is QUOTED-CHECKED prior art plus an explicit adapter, not a new exclusion.

The earlier u=m+1,v=m+3 collision prediction has gcd(u,v)<=2. It remains a valid prefix control but does not retain this additional guard. The following scaled family does.

## 2. Exact noninjective immersive axis jets

Put

    p(t)=t^2-t, q(t)=2t^3-3t^2+t,
    U=p(x)-2p(y)+xy*(52x-26+(176/3)y),
    V=q(x)-3q(y)+xy*(32-156x+156x^2-249y+264y^2).

The points (0,0),(1,0),(0,1) all map to (0,0). Both axis parametrizations have a node, while gcd(p',q')=1 proves immersion. In particular x=0 has a genuine finite same-x collision, not an auxiliary conductor decoration.

On y=0 the four derivative entries are

    U_x=2x-1, U_y=2+52x^2-26x,
    V_x=6x^2-6x+1, V_y=3+32x-156x^2+156x^3.

Their determinant is identically one. On x=0 they are

    U_x=-1-26y+(176/3)y^2, U_y=2-4y,
    V_x=1+32y-249y^2+264y^3, V_y=-3+18y-18y^2,

again with determinant one. These are complete polynomial axis identities. J(U,V) is nevertheless nonconstant.

## 3. All-index repeated-face family

For arbitrary g>=3, 2<=r<s and gcd(r,s)=1 set

    u=3g, v=5g,
    H=x^u*y^v+x^g*y^(3g),
    P=H^r+U, Q=H^s+V.                               (1)

These have the exact RNS rectangles, prescribed northeast monomials, complete monomial boundary roots and zero first ordinary lower x/y rows. The lower U,V have degree at most three in each variable. Their linear terms make both components' positive x- and y-exponent supports primitive, and gcd(u,v)=g>=3 remains.

H vanishes on the axes. Since r>=2, the power additions and their first derivatives preserve J=1 on BOTH entire axes, all three collisions, and the unit Jacobian at the three collision points.

Under x=tau X,y=tau^(-1) the first faces are exactly

    G_P=[X^g*(X^(2g)+1)]^r,
    G_Q=[X^g*(X^(2g)+1)]^s.                         (2)

All nonzero roots are repeated. This does not assert the full Keller system.

## 4. The exact native rows that reject the candidate

The complete expansion, without omitted mixed terms, is

    J(P,Q)=J(U,V)+rH^(r-1)J(H,V)+sH^(s-1)J(U,H).   (3)

The last term has highest x-exponent us+1. The preceding term has x-degree at most ur+2<us+1 since u(s-r)>1; the first term has x-degree at most four. The highest-x coefficient of U is 1+52y. Consequently

    [x^(us+1)](J-1)=s*y^(vs-1)*(2v+52(2v-u)y).      (4)

The highest-y coefficient of U is -2+(176/3)x. The identical degree comparison gives

    [y^(vs+1)](J-1)=s*x^(us-1)*(4u+(176/3)(v-2u)x). (5)

Both are nonzero because 2v and 4u are nonzero. Thus (1) is NOT Keller. If native row zero means x-degree u(r+s)-1, the first failed row is ur-2; the y analogue is vr-2. Exactly ur-2 and vr-2 initial rows vanish, and these depths grow without bound with r at fixed g and s=r+1.

Equations (3)-(5) prove the entire counterfamily without extrapolating finite tests. For any fixed prefix length it preserves that many rows on both edges, both whole axes, the nonzero constant coefficient, actual finite collisions, primitive supports, the arithmetic guard and repeated first faces while failing the middle rows.

## 5. Boundary of the control

The full opposite-edge corrected tower and its actual inhomogeneous endpoint are NOT asserted. Unit Jacobian along both axes is not global etaleness. A theorem using every native row, or a support-dependent finite system proved equivalent to them, is not refuted.

The checker replays four scaled instances, both faces and rectangles, the two failed rows, all collisions, their Jacobians, and independent symbolic versus monomial-convolution differentiation. Those finite tests calibrate the all-index argument; they do not prove its quantifiers or JC2.

OPEN
