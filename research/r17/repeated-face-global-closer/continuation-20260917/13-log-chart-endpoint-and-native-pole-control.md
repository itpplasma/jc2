# Complete slope-one endpoint and the missing native-pole adapter

17 September 2026. AUTHOR-PROOF for the displayed elementary identities and their stated consequences; independent mathematical review pending. The mechanism was preregistered in note 12. EXACT-COMPUTATION is supplied by verify_log_chart.py, not substituted for the all-row argument. Terminal verdict: OPEN.

## 1. Literal original-field chart and its polynomial membership inequalities

This note treats a SLOPE-ONE first mixed face, not every first-face slope. Let the shared first signed forms be H_E^r,H_E^s, with

    H_E=y^d C(xy), d>0, C in C[z] nonconstant,
    2<=r<s.

For the RNS slope-one face, d=v-u and C has degree u. The shared-face polynomial is provided by ../03-signed-face-adapter-and-prior-art.md at its author-proof scope. A legal scalar target change normalizes beta to one. Coprimality is not needed for the differential identity below; it is retained in the RNS application.

Use ONLY as bookkeeping in the original field

    t=1/y, z=xy, x=tz, y=1/t.

The canonical form is exactly

    dx wedge dy=t^(-1)dt wedge dz.                    (1)

This chart is birational but is not a polynomial source automorphism. Put

    P=t^(-rd)p(t,z), Q=t^(-sd)q(t,z).

The minimum signed-weight hypothesis makes p and q finite polynomials in t,z with

    p(0,z)=C^r, q(0,z)=C^s.

Original-plane polynomiality imposes ADDITIONAL inequalities: a monomial t^i z^j of p becomes x^j y^(rd+j-i), so

    i<=rd+j,                                         (2)

and a q monomial requires i<=sd+j. The original closed rectangle also bounds j by ru or su. Polynomiality in C[t,z] alone is not polynomiality of P,Q in C[x,y]. No formal root or coordinate replacement changes these membership requirements.

## 2. Native equation with the correct endpoint index and sign

Set D=t*d/dt and N=(r+s)d. Direct differentiation gives

    Jedge=(rd*p-Dp)*q_z-p_z*(sd*q-Dq),
    J_(x,y)(P,Q)=-t^(-N)Jedge.                       (3)

Consequently the complete constant-Jacobian identity is

    Jedge=-kappa*t^N.                                (4)

The endpoint is N, NOT N-1. The sign is negative. The difference from RNS note 10 is caused by the actual canonical density (1), not a convention one may ignore.

## 3. Whole generating identity, retaining all moving native coefficients

There is a unique formal root h=p^(1/r) in C(z)[[t]] with h(0,z)=C. Put

    K=h/C, xi=t*K^(-1/d),
    q=h^s+K^s*Theta(xi,z), Theta=sum_(j>=1) T_j(z)xi^j.

All fractional powers are binomial powers of units. xi=t+O(t^2) has a unique compositional inverse. Every T_j is rational in z. None is assumed to be a native coefficient or a polynomial.

For F=q/h^s, direct substitution in (3) first gives

    Jedge=r*h^(r+s-1)*((d*h-Dh)*F_z+h_z*DF).

Now F=1+C^(-s)Theta, and

    Dxi/xi=(d*h-Dh)/(d*h),
    xi_z/xi=-(h_z/h-C'/C)/d.

Substitution cancels the two h_z*Theta_xi terms exactly, yielding

    Jedge=M(t,z)*[d*C*Theta_z-C'*(sd-xi*d/dxi)*Theta], (5)
    M=r*h^(r+s-1)*(d*h-Dh)/(d*C^(s+1)),
    M(0,z)=r*C^(r-1).

The right side is evaluated at xi=xi(t,z), and Theta_z holds xi fixed. Equation (5) is an identity of full formal series derived from the native bracket. It is not interpolation from a finite prefix.

Writing L_j=d*C*T_j'-(sd-j)C'*T_j, comparison of (4) with (5) gives

    L_j=0 for j<N,
    r*C^(r-1)*L_N=-kappa.                            (6)

The change of variables and the unit M are triangular at t=0, which justifies both assertions. Higher rows remain part of the full equation (5); no termination of Theta is inferred.

## 4. Exact affine endpoint numerator

At N=(r+s)d, put W=C^r T_N. Then sd-N=-rd, and direct differentiation of W gives

    r*C^(r-1)*L_N=r*d*W'.

Thus every full pair at this scope satisfies

    W=-kappa*z/(rd)+c, c in C.                       (7)

This is an actual rational-coefficient consequence of the entire native equation. It is arbitrary in r,s and all multiplicities of C, but has the explicit slope-one guard.

At a root alpha of C of multiplicity e>=1, W has order zero or one. Therefore

    ord_alpha(T_N)=-r*e, or 1-r*e.                  (8)

Both are negative. In particular any hypothetical genuine slope-one polynomial survivor necessarily has corrected endpoint poles. There is NO polynomiality theorem for T_N here: N>sd, beyond the homogeneous polynomiality range. Treating this forced pole as an immediate contradiction would refute the formal adapter itself rather than exclude an actual polynomial pair.

For distinct roots alpha,beta of C, (7) also gives

    W(alpha)-W(beta)=-kappa*(alpha-beta)/(rd).         (9)

This is a non-diagonal vector of values of the corrected numerator modulo addition of one constant. It is not yet a vector of polar coefficients of an actual rational mate on original affine divisors. That identification is the missing adapter; no conductor, nonproper component, or finite critical point follows from (9) alone.

## 5. Entire rational equation: all-index negative control

For arbitrary nonconstant C, d>=1 and 2<=r<s set

    H=y^d C(xy),
    P=H^r,
    Q=H^s+(c-kappa*xy/(rd))/H^r.                     (10)

The original identity J(H,xy)=-dH gives J(P,Q)=kappa exactly. Its corrected endpoint is precisely (7), and all earlier corrected channels vanish. Q has genuine affine poles; it is not a polynomial mate. This tests the FULL rational equation, including kappa, not just any chosen number of homogeneous rows.

## 6. A corrected endpoint pole with ORIGINAL POLYNOMIAL Q

A stronger control fixes d=2,r=2,s=3 and alpha!=0:

    C=z-alpha,
    p=C^2+t^5,
    q=C^3+(3/2)t^5*C.

Equation (3) is exactly Jedge=-(3/2)t^10. In original coordinates,

    H=y^2(xy-alpha),
    P=H^2+1/y,
    Q=H^3+(3/2)y(xy-alpha),
    J(P,Q)=3/2.                                    (11)

Q belongs to C[x,y] and its whole support satisfies (2). P does not: its sole forbidden chart monomial is t^5, exceeding i<=rd+j=4 by one. No other polynomial-membership failure is being hidden.

Expanding q-p^(3/2), all coefficients before t^10 vanish. Thus all lower corrected channels vanish as well and

    T_10=-3/[8(z-alpha)], W=-3(z-alpha)/8.            (12)

The corrected endpoint has an actual pole, although the original Q is polynomial. Therefore the proposed implication 'T_N has a pole => the original Q has a pole' is REFUTED even under a full exact nonzero rational Jacobian, finite p,q, repeated first faces, and polynomial Q. What the control lacks is precisely the original polynomiality of P. Note 15 supplies an all-r extension after its separate preregistration.

## 7. Historical-shape and literature audit

The first shared power relation is not new; the proof in parent note 03 already gives its native adapter. The generating change is the existing RNS all-row method with a different CANONICAL DENSITY. The new contribution is the literal slope-one endpoint and the explicit polynomial-Q countercontrol, not a claim of priority for approximate-root methods.

Nguyen Van Chau, arXiv:0710.5212v1, Theorem 1.1 and equation (1.4), was checked in the primary source during this resumption, including a rendered page. Preservation of the degree ratio along dicritical Newton clusters is already known. It does not imply that the entire boundary parametrization consists of powers of one polynomial, or that its image is isomorphic to A1. No such theorem is imported here.

The global pole step fails historical shapes 1,2,11,13 if (9) is relabeled an original polar vector without proof. The complete identity (5) avoids shape 3, but does not by itself remove those failures. Shapes 14 and 15 are guarded by arbitrary r,s at the stated slope and the retained constant row. The slope-one guard is not erased. There is no degree_y induction, conductor-unit inference, Euler-budget contradiction, or support-count extrapolation.

## 8. Terminal composition

No universal first-face exclusion, literal source-line/BP/RB producer, forbidden conductor collision, or legal decreasing move is produced. The endpoint vector cannot currently be consumed as original affine pole data. The rational controls demonstrate why that missing map is substantive, not a notation change. Both original polynomial support wedges and all shared native rows still have to be used in one global argument.

Independent review and the full repository gate remain unperformed. The 75 exact verifier assertions check signs, indices, native membership, complete rational brackets, and the polynomial-Q falsifier; they do not establish unrestricted JC2.

OPEN
