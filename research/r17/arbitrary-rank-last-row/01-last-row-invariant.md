# The whole-mate determinant and its precise terminal limitation

Status: AUTHOR-PROOF of the displayed identities; independent review required. No novelty claim is made for the field-primitivity fact or the change-of-basis discriminant identity. These are supplied with proofs so that no external field theorem is being misread as JC2.

Use the actual original field `L=C(x,y)`, `p=P`, `K=C(p)`, `F=K(x)`, `d=deg_y P>0`, `a=lc_y P`, and `g(Y)=(P(x,Y)-p)/a`, monic of degree d. Let `Q` satisfy `J(P,Q)=kappa!=0`. The identities below even allow rational Q; original polynomiality is imposed explicitly when used.

## 1. Q generates the x-projection algebra, not necessarily the Keller field

The exact statement is

    L=C(p,x,Q).                                           (1)

Here is a self-contained proof. Put `E=C(p,x,Q)`. The derivation `partial_x` fixing p extends uniquely through the finite separable extensions and preserves E. In L,

    (partial_x Q)_p=-kappa/P_y,

so `1/P_y in E`. Likewise the derivation `partial_p` fixing x preserves E and satisfies `partial_p y=1/P_y`. If `m=[L:E]` and `u=Tr_(L/E)(y)/m`, differentiation of trace gives `partial_p u=1/P_y`. Hence `partial_p(y-u)=0`. But on L this derivation is `(1/P_y)partial_y` fixing x, whose rational-function constants are exactly C(x). Thus `y-u in C(x) subset E`, proving (1).

This proof has NOT removed x from the right side. The desired terminal statement remains `L=C(p,Q)`.

## 2. One determinant retains every row

Let `M_Q` be the multiplication matrix of Q in the original power basis `1,y,...,y^(d-1)` and define

    R(x,p,z)=det(z I-M_Q)=Norm_(L/F)(z-Q).                 (2)

By (1), R is the monic minimal polynomial of Q over F, not a repeated characteristic power. It is a single object retaining all mate coefficients, rather than a chosen finite subset of trace rows.

Let Gamma be the original-fibre connection matrix from U2 note 01. Multiplication and the connection satisfy

    M_Q' + [Gamma,M_Q] = -kappa M_(1/P_y).

Differentiating the determinant and using that `adj(zI-M_Q)` commutes with M_Q eliminates the commutator exactly:

    R_x = kappa Tr_matrix(adj(zI-M_Q) M_(1/P_y)).           (3)

Equivalently, substituting the actual field element Q yields

    R_x(x,p,Q) = kappa R_z(x,p,Q)/P_y.                    (4)

All derivatives in (3)-(4) fix p and the independent variable z. There is no suppressed lower connection row.

For d>1, Lagrange interpolation gives `Tr(1/P_y)=0`, so `Tr(Q)` is independent of x. Consequently

    deg_z(R_x) <= d-2.                                  (5)

The higher trace moments do NOT all have zero derivative; (3) retains their full contribution.

## 3. The norm-index square identity

Let C be the transition matrix whose columns are the coordinates of `1,Q,...,Q^(d-1)` in the original y-basis, and put `I=det C!=0`. Changing the trace Gram matrix gives

    disc_z R = I^2 disc_Y g.                             (6)

Taking the field norm of (4), and using the derivative/discriminant formulas for the two monic minimal polynomials, cancels their signs and gives

    Norm_(L/F)(R_x(x,p,Q)) = (kappa/a)^d I^2.             (7)

Indeed `P_y=a g_Y`, so the denominator norm contributes `a^d`; this factor is necessary in the nonmonic case. Formula (7) is a whole-block determinant identity, not a claim that the x-projection different is trivial.

If a is a nonzero constant and Q is an ACTUAL polynomial, monic division proves

    R in C[x,p,z],       C in Mat_d(C[x,p]),
    I in C[x,p],         Tr(Q) in C[p].                  (8)

If a is nonconstant, only the explicitly localized coefficient ring is obtained before a separate denominator-removal proof. A generic legal linear source direction can arrange constant a at total y-degree, but does not by itself decrease a well-founded rank invariant.

## 4. Falsify-first controls

### Polynomial automorphism with two repeated clusters

    P=x+(y^2-1)^3, Q=y.

This has J=1, rank d=6 over C(p,x), and

    R=(z^2-1)^3+x-p,  R_x=1, I=1.

At x=p there are two triple branch clusters, y=1 and y=-1. Neither arbitrary projection ramification nor multiple repeated clusters is forbidden. The actual Keller degree is one, independently of this rank-six projection.

A nontrivial composed control is `q0=x+y^2`, `P=q0^2+y`, `Q=q0`, with J=-1 and

    R=z^4-2p z^2-z+p^2+x.

### Rational primitive passing the identities with Keller degree two

    P=y^2,     Q_rat=-x/(2y),     J(P,Q_rat)=1.

Here

    R=z^2-x^2/(4p),   I=-x/(2p),
    Norm(R_x)=x^2/(4p^2)=I^2.

But `L=C(p,Q_rat)(y)`, `y^2=p`, and `x=-2Q_rat*y`, so the degree over C(p,Q_rat) is TWO. Q_rat is not polynomial, and (8) fails at p=0. This is not a JC2 counterexample. It is a concrete refutation of extracting terminal degree one from (1), (3), or (7) without the full original polynomial lattice.

### Arbitrary binomial cluster control

For m>=2, ell>=1 and `c=(m-1)ell-m!=0`,

    P=x^((m-1)ell)y^m,     Q_rat=xy/(c P)

has exact J=1. In `w=x^ell y` the equation is `w^m=p x^ell`, and

    Q_rat=x^(1-ell) w/(c p).

The rational primitive exhibits the forbidden base-parameter denominator 1/p. Passing all conjugate trace identities does not remove that denominator. The exceptional integer pair m=ell=2 has c=0 and is deliberately not divided by; it is the resonant logarithmic case of this model, not a computed primitive.

## 5. What has and has not been consumed

Equations (3) and (7) supply the requested basis-free whole-row object. Their polynomial-lattice form (8) is available in a legal monic source direction. The new critical norm in note 02 consumes the same all-branches/product idea to exclude an unbounded multi-cluster family, rather than merely leaving another recurrence.

No argument here forces I to be a unit in the arbitrary polynomial case, bounds all missing-boundary poles, removes every nonmonic coefficient denominator, or removes x from (1). In particular (7) is an equality of norms, not a positivity statement over C. The desired universal implication remains unproved and is not imported as a determinant slogan.

Exact evidence: the final `verify.py` includes native transport, discriminant/index and norm/index comparisons for six actual or explicitly rational controls. Its written proofs are (1)-(7); finite checks are calibration only. U2 provenance is `research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/01-generic-fibre-connection.md` on the pinned main. The terminal verdict remains OPEN.
