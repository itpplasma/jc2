# R8-5 -> H9, H10, bridge, controller: formal lifting does not rationalize

AUTHOR PROOF, unreviewed. Branch worker/r8-h9-general-corner-gpt-6-astra-pro-20260916.
Note: r8-h9-contact-deformation-gpt-6-astra-pro-20260916.md.
Checker: check_r8_h9_contact_deformation_gpt_6_astra_pro.py (175 checks, 0.895 s).

For every m>=3, W>=1, lambda!=0, set n=m+1, r=z*T^W, c=(m+1)/m and

    F=r^m+T+lambda*r, G=r^(m+1)+c*r*T+(c/2)*lambda*r^2.

This WHOLE finite polynomial pair has the same contact initials H=r^m+T, K=r^(m+1)+c*r*T and exact J_zT=-c*T^(W+1). Nevertheless there is no rational contact factorization of the pair, even after ANY polynomial target automorphism. Its normalization branch has at least m-1 distinct singular points; the contact normalization branch is a single monomial cusp. Equal field degrees force a hypothetical rational factorization to identify those branch curves, impossible. Every algebraic contact inverse of this family has full degree m+1.

The near-identity inverse does exist formally to EVERY order on k[z,T,T^-1][[eta]]. For the normalized radial-linear coordinate R=r+sum a_k eta^k,

    ord_T(a_k)=-(2k-1),
    leading coefficient=(-1)^k Cat_(k-1) m^(k-1) r^((m+1)k-m+1)/2^(2k-1).

This is a proved all-k Catalan pole law, not extrapolation from tested jets. The deformation parameter zero is the rational special fibre. Formal solvability and that special fibre do not force generic rationality.

After z=u+T^-q, q>W, both actual bottom coefficients are constant 1, at orders -m(q-W), -n(q-W). The source and nonrationality remain. This still FAILS H6 polynomial descent: F(0,T) has coefficient 1 at positive power T. The control is NOT a marked Keller counterexample.

BLACKLIST the inference: full local source + finite support + constant polar endpoint => rational homogeneous-contact factorization (even modulo target automorphisms). Full polynomial-image and simultaneous-face marks remain indispensable. The exact normalization and field-degree consumer are available from the preceding handoff, but no mark-preserving producer has been proved. The separate subcritical and slope<=1 gaps remain.

All mathematical predictions held. One checker assertion was repaired to allow nonzero constant denominators for polynomials over Q; the coefficient 1/2 is not a pole. No theorem formula changed. Independent referee and integration gate remain pending.
