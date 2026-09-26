# UFC consumption: same-source sector partition

**Disposition: scoped no-go for sign alone.** The reviewed sign condition is
not yet a contradiction to a nonautomorphism. On a common smooth projective
completion of one actual Keller source, the boundary splits completely for
each pencil; the sign condition controls only the target-polar horizontal
sectors. The remaining finite-valued and vertical sectors retain enough
uncontrolled data that the reviewed identities do not close the argument.

## Complete partition on one source

Take one actual polynomial pair (F=(P,Q)) with (dP\wedge dQ=dx\wedge dy),
and a common smooth completion (X\supset U=\mathbb A^2) resolving both
pencils. For the (P)-pencil (f_P:X\to\mathbb P^1_P), partition every
boundary prime exactly once as follows; make the symmetric partition for
(f_Q) by interchanging (P,Q). A prime may occur in both pencils' ledgers,
but its two roles are retained separately.

| (P)-pencil sector | Divisors and retained data | Relative differential contribution |
| --- | --- | --- |
| finite-valued horizontal | Every (D) with (P|_D) nonconstant and (Q) finite; retain each (D), (d_P(D),d_Q(D),k_D=\operatorname{ord}_D(dx\wedge dy)\ge0). This includes the marked strong common dicritical and every other finite-valued divisor. | (+k_DD); on each geometric generic component, every branch has Q-ramification excess (k_D). |
| Q-polar horizontal (H_P) | Every (E) with (P|_E) nonconstant and (q_E=-\operatorname{ord}_E(Q)>0); retain each (E,d_P(E),d_Q(E)). | (-(q_E+1)E); G09 tests (M_E-q_E\ge0). |
| vertical | Every (V) with (P|_V) constant, including all finite fibres and the (P=\infty) fibre; retain its coefficient (c_V), fibre multiplicity and all incidences. | (+c_VV) in the total-surface identity; it disappears only on the geometric generic fibre. |

The complete identity is
\[
\operatorname{div}_{\omega_{X/\mathbb P^1_P}}(d_{X/P}Q)
=\sum_D k_DD-\sum_{E\in H_P}(q_E+1)E+\sum_Vc_VV.\tag{LC-P}
\]
On each geometric generic component (C_i), retain all marked points
(B_{iD},B_{iE}), without merging divisors or coincident Q-values:
\[
\operatorname{div}_{C_i}(dQ_i)=\sum_Dk_DB_{iD}-\sum_E(q_E+1)B_{iE},
\quad
\sum_Dd_P(D)k_D-\sum_Ed_P(E)(q_E+1)=2\sum_i(g_i-1).\tag{GC-P/RH-P}
\]
The symmetric (Q)-pencil identity has every finite-valued (Q)-horizontal
divisor, every (P)-pole horizontal divisor, and every (Q)-vertical prime.
If a boundary prime is polar for both coordinates, it is retained in both
identities; this is not permission to combine terms from different sources.

At every finite critical value (p) of a marked (P|_{D_0}), retain the
complete fibre (F_p=\sum_{A\in\mathcal A_p}A+\sum_{V\in\mathcal V_p}m_VV).
For every component (C\subset F_p), the reviewed specialization is
\[
\sum_Dk_D(D\cdot C)-\sum_E(q_E+1)(E\cdot C)
+\sum_{V\in\mathcal V_p}c_V(V\cdot C)=2p_a(C)-2-C^2.\tag{VS}
\]
For each normalized branch (b\in D_0) over (p), its contact is split as
\[
\operatorname{ord}_b(P|_{D_0}-p)=
\sum_A\iota_b(D_0,A)+\sum_Vm_V\iota_b(D_0,V),
\]
and each affine component (A) also obeys
\[
\sum_{z\in S_A,\ Q(z)\ne\infty}(e_z-1)=d_A+r_A+2g_A-2.
\]
Thus contacts on affine-fibre closures are kept alongside those on vertical
boundary components. Multiplicity-weighting (VS) over the full fibre cancels
all (c_V)-terms and recovers RH-P; it gives no new bound on an individual
horizontal coefficient.

For point-centred vertical primes, the reviewed local formulas sharpen but
do not close this partition: over finite ((p,q)),
\(c_V=m+n-1+\epsilon_V^{\rm fin}\ge1\); over ((p,\infty)),
\(c_V=m-n-1+\epsilon_V^\infty\), with no fixed sign. The complete incidence
equation signs only its full finite-point residual. At target infinity its
excess and residual remain uncontrolled.

## What sign does and does not consume

G09's sign condition is exactly (M_E\ge q_E\) for every (E\in H_P) and
(M_E\ge p_E) for every (E\in H_Q), where
\(M_E=\max(-v_E(x),-v_E(y))\). A generic linear direction removes
cancellation on the finite polar set but cannot change these inequalities.
These tests cover the two polar-horizontal sectors only. They do not fix the
positive (k_D) contributions, any generic component genus, or any special
fibre coefficient/contact. In particular they do not imply that the complete
RH-P sum is impossible: the finite-valued branches are exactly the positive
ramification budget in that identity.

The reviewed actual-source control leaves a specific possible profile:
a Q-polar, one-component, noncritical (P)-dicritical (E) over a common
derivative basepoint, plus a distinct strongly non-equisingular common
dicritical (D_0) with both restriction degrees at least two. Le–Weber does
not exclude this profile. The formal scalar assignment reviewed in G10c is
compatible with the cited scalar restrictions, while the rational full-J
families show that RH-P and the generic canonical-divisor identity alone do
not bound (k_{D_0}). Those controls are not actual polynomial sources and
are not combined into one.

## Exact remaining obligation

The generic ledger loses vertical data. The special-fibre ledger retains it
but supplies no uniform estimate. For the proposed specialization route,
select a complete-fibre component (C) with (D_0\cdot C>0); the exact
unresolved residual is
\[
k_{D_0}(D_0\cdot C)=2p_a(C)-2-C^2
-\sum_{D\ne D_0}k_D(D\cdot C)
+\sum_E(q_E+1)(E\cdot C)-\sum_Vc_V(V\cdot C).\tag{7}
\]
One must prove, for the same actual polynomial pair, a source-uniform bound
on this full residual (with a consistent (C)-selection), or give another
source-global argument that uses the two G09 sign conditions and rules out
the entire survivor. It must retain all horizontal (D,E), every generic
component, all finite critical fibres and their affine/vertical incidences,
and the infinity vertical coefficients. In particular, the target-infinity
formula has no sign without an estimate on \(\epsilon_V^\infty\); the
finite-point formula signs only the complete neighbouring residual, not the
marked branch. No such bridge is in the reviewed controls, so the
sign-to-contradiction implication remains open. This is the consumer gap;
it does not assert that such a source exists.

## Controls read

This partition uses the reviewed scopes in G09 generic projection sign,
G10b boundary-gradient adapter, G10d's correction of the degree-one inference,
the G10c v3 review, the finite-ramification adapter and its review, the
vertical-specialization result and review, and the vertical-divisor-incidence
result and independent review. In particular, surface noncriticality on (E)
does not force (\deg(P|_E)=1), and the cross-component normalizer-membership
no-go does not supply a missing polar restriction.
