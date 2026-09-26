# Exact singular-fibre restriction from the forced polynomial member

**Scoped narrowing, no source exclusion.** This note continues the reviewed
all-d packet `astra-xhigh-20260926T013522Z/result.md`. It assumes its literal
source hypotheses over C: the same finite P,Q in I=C[s,t] intersect C[u,c],
J(P,Q)=kappa in C*, and the complete arrays/endpoints. It uses its actual
polynomial H=Q^2-P^3-P in I, of exact t-degree d+1, with the retained
leading coefficient -kappa*s^(d+2)*(s-1)^d. No formal or rational replacement
is made.

## Complete singular schemes of H's finite fibres

The full exact-J equations for this same H are

    J(P,H)=2*kappa*Q,
    J(Q,H)=kappa*(3*P^2+1).

Since the matrix of derivatives of (P,Q) has determinant kappa, the two
identities imply the scheme-theoretic critical ideal

    (H_s,H_t)=(Q,3*P^2+1).

For a fibre H=h, its singular scheme is therefore

    (H-h,H_s,H_t)=(Q,3*P^2+1,-P^3-P-h).

Modulo 3P^2+1, one has P^3+P=2P/3, so this ideal is equivalently

    (Q,3*P^2+1,2P/3+h).

It is empty unless h^2=-4/27. For either h with h^2=-4/27 it is exactly

    (Q,P+3h/2),

because 3(-3h/2)^2+1=0. Thus each of the two possible singular fibres is
the scheme-theoretic inverse image under F=(P,Q) of the single point
(-3h/2,0). Every such inverse-image point is reduced: F has invertible
differential everywhere. The inverse image is finite (each point is isolated
in a finite-type affine fibre), though it can be empty because dominance does
not imply that these particular target points lie in F(C^2).

The target cubic y^2=x^3+x+h has just this one ordinary node when
h^2=-4/27; its repeated root is x=-3h/2 and its other root is 3h. Since F
is etale, every singular point of H=h is locally an ordinary node, and there
are no other singular points. No claim is made that either singular fibre
occurs or that its inverse image has a prescribed cardinality.

## Why this does not close the source system

This uses the exact equations and the genuine degree-d+1 member, so a formal
primitive or rational mate with retained poles does not satisfy the premise
H in I and cannot be used as a counterexample or as a source pair. Likewise
the zero-J full-power control in the earlier packet lacks the invertible
differential needed for the critical-scheme argument. The residue correction
Phi_d(A2)=(2d-1)/(4d)*Psi_d(A1^2) must still be imposed; it leaves a nonempty
exceptional hyperplane for every A1, even after A1=(R/S)U, deg U<=3d.
Consequently another single linear residue condition cannot empty the
exhibited all-d coefficient locus.

The singular-fibre statement only restricts H after a full source solution
exists. It does not determine whether either special target point is omitted,
exclude a finite etale inverse image, or force a contradiction with the
retained endpoint rows. The unresolved task is still to solve or exclude the
complete same-source polynomial system, including both exact-J equations,
the degree-d+1 leading term, all finite P,Q arrays, and every literal
membership row. This is an exact scoped narrowing, not a global W16 result.
