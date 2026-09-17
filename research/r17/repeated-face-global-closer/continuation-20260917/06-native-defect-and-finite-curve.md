# Full native defect: two-sidedness and an actual finite lower-critical curve

Status: AUTHOR-PROOF. Independent mathematical review pending. Recovered from the previously delivered local continuation; not a new result of the resumption. Terminal verdict: OPEN. Checker: verify_continuation.py, core section. No finite regression is substituted for the all-support proof.

## 1. An actual affine curve

Let P=H^r+U and Q=H^s+V be polynomials with J(P,Q)=kappa in C*, H nonconstant, 2<=r<s. Put

    W=rV-sUH^(s-r), D0=J(U,V), Delta=D0-kappa.

The exact native identity is

    D0+H^(r-1)J(H,W)=kappa.                           (1)

**Theorem C.** D0 is nonconstant. The nonempty affine scheme

    C_H=Spec C[x,y]/(D0)

has dimension one, is disjoint from H=0, and carries the explicit unit

    H^(-1)=kappa^(-1)H^(r-2)J(H,W).                  (2)

At every closed point of C_H the lower map (U,V) has differential rank exactly one, while (H,W) has nonzero Jacobian. No point of this curve is a critical point of the original map (P,Q).

**Proof.** If D0 were constant, (1) and the nonunit H would force D0=kappa. The normal-cofactor rigidity theorem in ../04-normal-cofactor-rigidity.md would then force H constant, a contradiction. Thus D0 is a nonconstant polynomial over C and its zero scheme is a nonempty affine hypersurface. Equation (1) is a Bezout identity for (D0,H), and reduction modulo D0 gives (2), including nonreduced strata. On that scheme J(H,W)=kappa H^(1-r) is a unit. If dU=dV=0 at a point, both dP and dQ would be scalar multiples of dH, contradicting J(P,Q)=kappa. Since D0=0 there, the lower differential has rank exactly one. QED.

The first signed-face adapter in ../03-signed-face-adapter-and-prior-art.md supplies an actual polynomial H_E with in_w P=H_E^r and in_w Q=H_E^s. Thus U_E=P-H_E^r and V_E=Q-H_E^s are original polynomials with strictly higher minimum w-weight, and Theorem C applies literally to C_(H_E). This is NOT a proved same-x collision divisor, conductor divisor, or P-critical locus. Replacing the lower-critical curve by any of those objects is an unsupported inference.

## 2. Arbitrary-support transverse extremes

Orient 0<u<v, set H=x^u y^v and retain arbitrary polynomials U,V. Define

    lambda(x^i y^j)=uj-vi, c=u-v<0,
    E=u*y*d/dy-v*x*d/dx.

For a nonzero polynomial, lambda_max and lambda_min denote its largest and smallest nonzero grades.

**Theorem D.** If P=H^r+U, Q=H^s+V and J(P,Q)=kappa!=0, with 2<=r<s, then

    lambda_max(J(U,V)-kappa)>=v,
    lambda_min(J(U,V)-kappa)<=-u.                    (3)

All polynomial supports are allowed. Coprimality is not needed. The defect is therefore nonzero, nonconstant, and two-sided in this grading.

**Proof.** Put d=s-r>0 and W=rV-sH^d U. Direct differentiation gives

    J(H,W)=H/(xy)*E(W),
    J(U,H)=-H/(xy)*E(U),
    Delta=-H^r/(xy)*E(W),                           (4)

and

    r*kappa=J(U,W)-s*d*H^d/(xy)*U E(U)
                         +r*H^r/(xy)*E(W).         (5)

The displayed monomial quotients are actual polynomials for these indices. A bracket of homogeneous grades a,b has grade a+b-c, or vanishes.

The constant Jacobian at the origin makes the linear parts of U,V independent: H^r,H^s have no linear terms. At least one of U,V therefore has a nonzero y-linear coefficient. If V has one, so does W, because H^d U has no linear terms, and lambda_max(W)>=u.

Otherwise U has a y-linear coefficient. Let M=lambda_max(U)>=u>0. If W=0, or N=lambda_max(W)<M, the middle term of (5) has the unique highest grade 2M-c>0. Its coefficient is the nonzero polynomial

    -s*d*M*H^d/(xy)*U_M^2.

The first term has grade at most M+N-c<2M-c; the last at most N-c<2M-c; the left side has grade zero. Contradiction. Killing a grade-zero W component by E only removes terms. Thus lambda_max(W)>=u in every case.

Similarly at least one of U,V has an x-linear coefficient. If V does, W does and lambda_min(W)<=-v. Otherwise put m=lambda_min(U)<=-v<c<0. If W=0, or n=lambda_min(W)>m, the middle term of (5) has unique lowest grade 2m-c<0 with nonzero coefficient

    -s*d*m*H^d/(xy)*U_m^2.

The first term has grade at least m+n-c>2m-c, the last at least n-c>2m-c, and the left side has grade zero. Contradiction. Therefore lambda_min(W)<=-v.

Neither nonzero extreme just obtained is killed by E. Multiplication by H^r/(xy) shifts grades by -c. Equation (4) gives

    lambda_max(Delta)>=u-c=v,
    lambda_min(Delta)<=-v-c=-u,

as required. QED.

This retains the complete nonlinear U E(U) term. It is not a four-chain uniqueness argument extrapolated to more support: uniqueness was proved only under the explicitly assumed extreme inequalities, with every other grade retained.

## 3. Sharp hostile control and failed descent inference

Take the identity Keller map P=x,Q=y, but the same auxiliary H=x^u y^v and U=x-H^r,V=y-H^s. Then

    Delta=-rH^(r-1)H_x-sH^(s-1)H_y.

Its grades are exactly v and -u, so the bounds are sharp. Theorem C also produces a genuine finite lower-critical curve for this decomposition, with H a unit on it.

This is NOT an RNS remainder rectangle: U,V cancel the northeast monomials. It does not refute a theorem using that literal rectangle. It does refute declaring two-sidedness, the finite lower-critical curve, rank-one lower criticality, or its unit H incompatible with every polynomial Keller map.

A shear P=x+y^k,Q=y adds the defect grade (k-1)u+v. Signed defect width is not invariant under legal source shears. No strict legal descent is proved.

On a projective completion of a normalized component of C_(H_E), the unit identity gives

    (r-1)div(H_E)+div(J(H_E,W_E))=0,

supported at the omitted points. This is the same equation, not an independent Euler or intersection inequality. A global restriction using the actual RNS remainder support and both native edges remains absent. Source-line, BP, RB and the conductor consumer are not triggered.

OPEN
