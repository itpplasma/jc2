# Attained infinity slope reduction

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This repairs one part of the pure-monomial infinity exception. It does not
prove the scalar equations inside the resulting support polytope and does not
replace intermediate-bracket transport.

## 1. First attained lower slope

Work in the 2:3 square-core normalization with source-root action

    A(zeta*z,zeta^alpha*t)=A(z,t),   zeta^beta=1,
    g=beta*d,  Delta=beta-alpha,

and write

    A=t^(2g)+sum_(k=1)^(2g) u_k(z)t^(2g-k),
    B=(A^(3/2))_+=sum_(l=0)^(3g) v_l(z)t^(3g-l),

with Laurent coefficients in `C[z,z^(-1)]` and `beta|g`.

Assume the full normalized scalar identity is

    [A,B]=c*z^(Delta-1),   c!=0,                             (1)

so its t=0 coefficient is nonzero as well.

If the prescribed infinity face of A is pure monomial, define the first
attained lower coefficient slope

    sigma_c=max_(u_k!=0) deg_z(u_k)/k.                      (2)

The scalar row implies that the set in (2) is nonempty. By definition,

    deg_z(u_k)<=sigma_c*k.                                  (3)

Expanding

    A^(3/2)=t^(3g)(1+sum_k u_k*t^(-k))^(3/2)

shows coefficientwise that every monomial in v_l has the form
`u_(k_1)...u_(k_r)` with `k_1+...+k_r=l`. Therefore

    deg_z(v_l)<=sigma_c*l.                                  (4)

At t=0, the coefficient of (1) is the bracket of the constant and linear
coefficients:

    [A,B](z,0)=u_(2g)'*v_(3g-1)-u_(2g-1)*v_(3g)'.            (5)

The constant-in-t coefficients have z-exponents in `beta*Z`. Any nonzero
monomial contributing to z^(Delta-1) in (5) therefore contains a nonzero
constant coefficient exponent r in `beta*Z` and a companion exponent

    s=Delta-r.

If r>0 then r>=beta. If r<0 then s>beta. Equations (3)-(4), with indices at
most 2g and 3g, give the exact lower bound

    sigma_c>=beta/(3g).                                    (6)

Since `0<Delta<beta` and `g>=beta`,

    beta/(3g)>Delta/(5g-1).                                 (7)

## 2. The attained face is nonmonomial

Use the weighted degree

    wt(z^e*t^j)=e+sigma_c*j.

The top weights of A and B are `2g*sigma_c` and `3g*sigma_c`; the bracket
lowers weight by `1+sigma_c`. By (6)-(7), the scalar row (1), of weight
`Delta-1`, is strictly below the leading bracket weight

    (5g-1)*sigma_c-1.

Thus the attained leading face satisfies the homogeneous zero-bracket
equation. Retain here the square-core leading relation

    B_*^2=A_*^3,                                           (8)

which is part of the square-core construction; zero bracket alone is not a
substitute for (8). Monicity and (8) give

    A_*=G_*^2,  B_*=G_*^3,  deg_t(G_*)=g.                    (9)

Because sigma_c is attained by a lower coefficient, G_* is nonmonomial. This
is the point: the original pure-monomial face is replaced by a lower,
nonmonomial attained face.

## 3. Restored finite slope list

The source character on the attained face and the nonmonomial proper-power
root give the usual deck form

    theta_c=(alpha-sigma_c)/beta=a/h,
    gcd(a,h)=1,  1<=h<=g.                                 (10)

Here `sigma_c<alpha` because the prescribed alpha-face was pure monomial.
Hence `theta_c>=1/g`. The same strict leading-face loss used for the ordinary
infinity endpoint now gives, for every defect monomial
`z^(alpha*k+beta*m)t^(2g-k)`,

    rho_0-k<=m<-theta_c*k,                                 (11)

and therefore

    M_k<=max(0,k-rho_0-floor(k/g)).                         (12)

This makes the pure-monomial branch a finite attained-slope support problem.
It does not force the intervals in (11) to be empty. The remaining target is
to combine (11) with the scalar/canonical-tail equations and all zero-resultant
components, or to prove a universal intermediate-bracket transport theorem.

## 4. Scope

The argument assumes the full square-core leading relation (8), the source
character, the scalar row (1), and the original degree bounds that make
`sigma_c` finite. It is not a coefficient-field descent theorem, not a
polynomial inverse theorem, and not a claim that the pure-monomial hostile
one-step family becomes Keller. It supplies only a route from the exceptional
face to a lower nonmonomial face where the existing two-ended support theorem
applies.
