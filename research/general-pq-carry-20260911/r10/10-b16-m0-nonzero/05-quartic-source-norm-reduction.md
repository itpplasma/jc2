# R10-10: a quartic source cover and exact complementary norms

Decision: FOLLOW THROUGH on the source-specific norm fallback, retaining m0!=0.
Status: AUTHOR PROOF of the all-strata norm reduction below, not of nonexistence. The identities stated here are frozen predictions for the accompanying symbolic checker before execution.

Fix a retained paired (lambda,xi), put b=xi^2, m=m0!=0, p=2d-1, and use the complete actual source equation of notes 02–04. Set

    u=m/xi,
    P_u(z)=z^4+u*z^3-z^2+u*z,
    C_u(z)=P_u(z)/z=z^3+u*z^2-z+u.                       (1)

No new square root is chosen: xi is the retained source root. In these coordinates

    chi=u^p/xi.                                          (2)

Thus all u!=0, and hence every chi!=0, must still be retained.

## 1. Exact source allocation on a fixed quartic cover

Let D be the polynomial in note 04, equation (15). Direct substitution gives

    q(y)^4 * (y-P_u(2*xi*y/q(y))) = y*D(y).               (3)

This is a polynomial identity after clearing the displayed powers of q. For a full source solution A divides D, and q and y are units in

    L=K[y]/(A).

Therefore the element

    z=2*xi*y/q(y) in L                                   (4)

is invertible and satisfies

    y=P_u(z),
    q(y)=2*xi*C_u(z).                                    (5)

In particular z generates ALL of L, because y is the polynomial P_u(z). There is a unique monic polynomial H(z) with

    L is isomorphic to K[z]/(H),   deg H=2d.              (6)

This is an isomorphism of finite algebras including their nilpotents. Repeated A roots are not replaced by a reduced root set. Both z and P_u(z) are units modulo H.

## 2. The complete source intersection polynomial

Define the monic degree-4d polynomial

    R(z)=q(P_u(z))-2*xi*C_u(z).                           (7)

Then H divides R. Write

    R=H*K,  H,K monic, deg H=deg K=2d.                   (8)

Also

    R(0)=-m,
    H(0)*K(0)=-m.                                        (9)

This is not a claim that an arbitrary factorization (8) reconstructs a differential solution. The differential cofactor identity in section 5 must still be imposed.

## 3. A uniform source norm with no discriminant localization

Theorem. For every polynomial q with q(0)=m, whether or not it solves the residual system,

    Res_z(P_u,R)=-m^4.                                   (10)

Proof. The factors z and C_u of P_u are coprime since C_u(0)=u!=0. Modulo z, R=-m; modulo C_u, one has P_u=0 and R=m. The determinant norm in K[z]/(P_u), or multiplicativity of the resultant, therefore gives (-m)*m^3=-m^4. This proof is valid when C_u has repeated roots. No squarefreeness, nonzero discriminant, or choice of four distinct source roots is used. QED.

In particular H and K are both coprime to P_u. This retains all discriminant-zero fibres instead of silently inverting a source discriminant.

## 4. Complementary norm values forced by the full source

Under the algebra isomorphism (6), multiplication by P_u(z) is multiplication by y in K[y]/(A). Since deg A=2d is even, its norm is the constant coefficient of the monic polynomial A/lambda. Hence

    Res(H,P_u)=-m^2/(4*lambda).                           (11)

Using (8), (10), and the even resultant sign gives

    Res(K,P_u)=4*lambda*m^2.                              (12)

Both right sides are nonzero on the actual source. The selected leading root is retained explicitly in these norm values; switching lambda without its paired xi changes the target.

Equations (8)–(12) are source-specific finite-degree algebraic constraints valid for every d>=5. They do not depend on a free-module assumption for the original residual algebra over chi; the quotient K[z]/(H) here is free of its explicit rank 2d over the coefficient FIELD of a geometric fibre.

## 5. The differential row must not be dropped

The full source equation is exactly

    D=(8/3)A*(4yA'-6A+3q^2-3mq+2by).                    (13)

The quartic allocation only gives A|D. The actual quotient D/A in (13), with its derivative and ALL coefficients, is an additional requirement. It is the missing condition in a norm-only or generic-factor argument.

In particular, neither the nonvanishing (10) nor the existence of a degree-2d factor H of R proves emptiness. The terminal source-specific norm target is to show that (8), the exact values (11)–(12), and the FULL cofactor row (13) cannot hold simultaneously at the paired leading data.

## 6. Ramification and exceptional points are retained explicitly

At any common root z0 of R and P_u', one has P_u(z0)!=0 by (10), and z0!=0 because P_u'(0)=u!=0. Differentiating C_u=P_u/z gives

    C_u'(z0)=-P_u(z0)/z0^2 != 0.

Consequently

    R'(z0)=-2*xi*C_u'(z0)!=0.                            (14)

Thus R, and any divisor H, has only a SIMPLE root at a ramification point of P_u. This is a forced transversality statement; it does not exclude such a root. Repeated roots of R away from these critical points remain allowed.

The possible A,G pole cancellation from note 04 is represented by

    z=-u,  P_u(-u)=-2u^2,  2xi*C_u(-u)=4m.              (15)

It is exactly the stratum H(-u)=0. Moreover

    P_u'(-u)=u*(3-u^2).                                  (16)

Thus at u^2=3 a cancellation root, if present, must be simple by (14). It is not legitimate to remove u^2=3 or H(-u)=0 from the fibre.

No generic critical-value assumption is used anywhere above. The source quartic may have repeated roots or colliding critical values, subject only to u!=0.

## Checker predictions frozen before execution

- Expanding (3) gives exactly y*D.
- The Sylvester resultant in (10) equals -m^4 for direct small-degree control polynomials, including coefficient-zero controls; the proof above is uniform.
- Formula (13) is identical to E=0, not merely to its high rows.
- Equations (15)–(16) hold symbolically in u.
- The unforced sibling connection differs from the actual source by the nonzero term in note 04; the checker must retain this falsifier.

## First gap / next decision

The source norm has been constructed and its nonvanishing proved on EVERY actual nonzero-m0 fibre. What is not proved is that the complete differential row would force one of these norms to vanish. The exact finite algebra of note 03 therefore remains the primary terminal target. Continue with (13) and the complete factor allocation rather than declare the norm identity itself an exclusion.
