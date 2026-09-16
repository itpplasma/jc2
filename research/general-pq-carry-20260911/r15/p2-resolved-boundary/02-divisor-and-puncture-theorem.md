# Joint divisor equation and the actual generic-fibre punctures

2026-09-16. AUTHOR-PROOF; independent review pending. Work on the fixed model
of 01-fixed-model.md. This is a direct original-source calculation, not a theorem
about the auxiliary eigenfunction field.

## 1. Canonical labels and both coordinate pole divisors

Put omega=dx wedge dy, K_omega=div_X(omega)=sum_i k_i E_i, and a_i=k_i+1.
There are no nonboundary components of K_omega. Let P_inf=p^*(infinity),
Q_inf=q^*(infinity). The generically finite morphism

    phi=(p,q): X -> P1 x P1

has a nonzero determinant section of omega_X tensor phi^*(omega_target)^-1.
Call its effective divisor R_phi. It is supported on D, since the determinant
is a unit on U. The target rational form dr wedge ds has divisor
-2(infinity x P1)-2(P1 x infinity). The Keller identity therefore gives

    K_omega = -2 P_inf -2 Q_inf + R_phi.                 (D1)

At every boundary component,

    k_i + 2 ord_Ei(P_inf) + 2 ord_Ei(Q_inf) >= 0.        (D2)

This is an equality of specified divisors, not just of line-bundle classes.
It includes determinant vanishing on contracted components; replacing R_phi by
only the noncontracted ramification components would be incorrect.

At a generic point of a component mapping onto a curve in the finite target,
let e be its ramification index over the target curve. In characteristic zero
the tangential residue extension is separable; a target transverse parameter
pulls back as u^e times a unit. The wedge determinant has order e-1. Hence

    k_E=e-1,   a_E=e>0.                                 (D3)

If E is contracted to a finite point, (D2) still gives k_E>=0; no equality with
an invented curve ramification index is asserted there.

For comparison with a logarithmic-frame calculation, put p_E=ord_E(P),
q_E=ord_E(Q), allowing negative values. If (p_E,q_E)!=(0,0), then locally
P=u^p A(u,t), Q=u^q B(u,t) with A,B units, and

    ord_E(dP wedge dQ) >= p_E+q_E-1,
    a_E-p_E-q_E >= 0.                                  (D4)

The leading coefficient is A B (p_E dlog B-q_E dlog A) along E.
Equality in (D4) requires this coefficient to be nonzero. Leading cancellation
can be arbitrarily important and must not be discarded. For p_E=q_E=0,
regularity gives k_E>=0 instead of a fictitious logarithmic pole.

## 2. Integral boundary adjunction

Write val_D(E_i) for boundary valency. Since D is SNC and every E_i is P1,
adjunction gives

    a_i E_i^2 + sum_(j adjacent i) a_j = val_D(E_i)-2.  (D5)

The labels can also be generated without adjunction. Initially a_L=-2. A blowup
at a smooth point of one boundary component of label a creates label a+1; a
blowup at a boundary node of labels a,b creates label a+b. These formulas follow
by pulling omega back in coordinates. They imply:

* adjacent labels are coprime;
* an edge never joins a strictly positive label to a strictly negative one;
* a zero-label component has only neighbors of label +1 or -1.

Proof is induction from the initial line: a smooth blowup joins a to a+1,
and a node blowup subdivides (a,b) into (a,a+b),(a+b,b), preserving gcd and
sign separation. These are genuine restrictions of a boundary produced from
A2, but they are NOT the assertion that positive labels cannot occur.

## 3. Placewise classification on the generic P-fibre

Let K=C(P), let k be an algebraic closure of K, and let Cbar be the smooth
projective geometric generic p-fibre. Use the same original-field generic
integrality input as R14-P2/02. A boundary component is p-horizontal when
p|E:E->P1 is nonconstant. Write h_E=deg(p|E).

Over k each p-horizontal E gives exactly h_E distinct points of Cbar\U_k.
They are simple intersections with E for the generic P-value. A component
vertical for p gives none. There are two, and only two, cases:

**Finite q.** If q is finite at the generic point of E, the associated points
are exactly the finite-q missing points T_k of R14-P2. At each of them,

    ramification of q:Cbar->P1 = a_E = k_E+1 >= 1.      (P1)

**Pole q.** If q(E)=infinity and b_E=-ord_E(Q)>0, then

    k_E=-b_E-1,   a_E=-b_E<0.                           (P2)

In particular no zero-label component is p-horizontal. The same assertions
hold with P and Q interchanged.

Proof: over the geometric generic base choose t=P locally transverse to the
fibre and u normal to E. In the finite case, after a separable local residue
extension, Q-Q_E(t)=u^e times a unit. Therefore
ord_E(dP wedge dQ)=e-1. In the pole case Q=u^-b times a unit and this order is
-b-1. The equality dP wedge dQ=kappa omega proves (P1)-(P2). Taking a generic
fibre removes the finitely many branch values of p|E; there are h_E separate
geometric points, even when some have the same q-value. The open normalization
identification in R14-P2/02 identifies exactly the finite ones with T_k.

Consequently the R14 principal-parts module can be indexed on THIS boundary as

    S_k/Gamma_k = direct-sum_(E p-horizontal, a_E>0)
                   direct-sum_(v in E_eta(k)) PP(Q-Q(v)).        (P3)

This uses R14's proved exact sequence; it is not another proof that the quotient
vanishes. A label-one component contributes its full integral-character ladder.
An argument that only records a_E-1 would lose all its unramified missing points.

## 4. Relation to the boundary-Hamiltonian zero fibre

When d is reduced and contains the finite image curve of a noncontracted E,
its order at the generic point of that target curve is one. Thus for the actual
boundary divisor used in O-2026-09-09,

    m_E := ord_E G = e_E = a_E                         (D6)

at each selected noncontracted finite-image boundary component. This equality
is not asserted for components contracted to target points, nor for auxiliary
covers. On U the divisor G=0 is reduced, since F is etale and d is reduced.

The remaining problem is to exclude the positive p-horizontal boundary
components, not to replace them by pole components or suppress their labels.
(D1)-(D6) prove neither that exclusion nor degree one. They give a simultaneous
canonical/pole/fibre test on every proposed original-source resolution.
