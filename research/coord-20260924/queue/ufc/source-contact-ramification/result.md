# UFC_SIGN: branchwise contact-to-ramification adapter

24 September 2026. **AUTHOR-PROOF WITH SCOPE; no source-uniform bound obtained.**

## Exact source, selector, and claim

Fix one actual polynomial Keller pair $F=(P,Q):\mathbb A^2_{\mathbb C}\to\mathbb A^2_{\mathbb C}$ with $dP\wedge dQ=dx\wedge dy$. Use one smooth projective model $f:X\to\mathbb P^1_P$, isomorphic over that same $\mathbb A^2$, on which the complete relative-canonical divisor identity holds:
\[
\operatorname{div}(\eta)=\sum_{D\in\mathcal D}k_DD
-\sum_{E\in\mathcal E}(q_E+1)E+\sum_Vc_VV,
\qquad \eta=d_{X/P}Q. \tag{LC}
\]
Here $\mathcal D$ is every horizontal boundary divisor where $Q$ is finite at its generic point, $\mathcal E$ is every horizontal $Q$-pole with $q_E=-\operatorname{ord}_E(Q)>0$, and $V$ ranges over every vertical boundary divisor, with its actual coefficient $c_V$. Refine the model over the boundary as needed so the chosen finite fibre and all boundary branch incidences are resolved; recompute and retain the full divisor lists on the refined model.

Let $D_0\in\mathcal D$ be marked, and let $p\in\mathbb A^1$ be a critical value of $P|_{D_0}$. Write the complete fibre
\[
F_p=\sum_{C\in\mathscr C_p}m_CC,
\qquad \mathscr C_p=\mathcal A_p\sqcup\mathcal V_p,
\]
where $\mathcal A_p$ are the closures of the affine irreducible components of $P^{-1}(p)\cap\mathbb A^2$, each with $m_A=1$, and $\mathcal V_p$ are all vertical boundary components. Before listing branches, fix one component $A=\sigma(p)\in\mathcal A_p$; every term below uses this same $A$. The identities hold for any preselected component, including one with no $D_0$-incidence.

The claim is an exact branch-labelled relation between the $P|_{D_0}$ contact carried by this $A$ and the signed divisor order of $d(Q|_A)$. It does not assert a bound on $k_{D_0}$, $c_V$, or the other horizontal terms.

## Incidence notation and contact split

Work on a further boundary resolution where the selected affine component and the strict transform of $D_0$ are smooth and represent their normalizations; resolve their branch incidences with the complete fibre. For $T\ne A$, write
\[
I_z(T,A)=\operatorname{ord}_z(T|_A)
\]
for the local intersection order at $z\in A$, zero when $T$ does not pass through $z$. For a normalized branch $b\in\widetilde D_0$ over $p$, write $\iota_b(C)$ for the order of the local equation of a fibre component $C$ along that branch. Thus distinct normalization branches are never merged, and contacts at an $A\cap V$ point retain both incidences. The fibre equation gives, branch by branch,
\[
e_b:=\operatorname{ord}_b(P|_{D_0}-p)
=\sum_{A'\in\mathcal A_p}\iota_b(A')
+\sum_{V\in\mathcal V_p}m_V\iota_b(V). \tag{C}
\]
For the selected $A$, let $Z_A(b)$ be the points where that normalized branch meets $A$. Symmetry of local intersection multiplicity gives
\[
\iota_b(A)=\sum_{z\in Z_A(b)}I_z(D_0,A)
=e_b-\sum_{A'\ne A}\iota_b(A')-\sum_Vm_V\iota_b(V). \tag{C-A}
\]
A vertical-only branch has $\iota_b(A')=0$ for every affine component; its entire $e_b$ remains in the displayed vertical sum and is not assigned to an affine ramification point.

## Branchwise relative-differential identity

For each $A\in\mathcal A_p$, the fibre multiplicity is one. Adjunction and $F_p|_A=0$ give the line-bundle identity
\[
\omega_{X/\mathbb P^1}|_A\simeq
\omega_A\!\left(\sum_{C\ne A}m_C(C\cap A)\right).
\]
On the dense affine part this identification sends $\eta$ to the ordinary differential $dq_A=d(Q|_A)$, hence it does so as a rational section on all of $A$. In particular, if
\[
\rho_A(z)=\operatorname{ord}_z(dq_A),
\]
then the order of $\eta|_A$ as a section of $\omega_{X/\mathbb P^1}|_A$ is
\[
\rho_A(z)+\sum_{C\ne A}m_C I_z(C,A). \tag{1}
\]
The second term is the necessary correction at every intersection of two fibre components. It includes other affine components as well as every $A\cap V$ intersection.

Intersecting the complete identity (LC) with the normalized branch $z$ of $A$, and using (1), yields the pointwise formula
\[
\boxed{
\rho_A(z)=
 \sum_{D\in\mathcal D} k_D I_z(D,A)
 -\sum_{E\in\mathcal E}(q_E+1)I_z(E,A)
 +\sum_{V\in\mathcal V_p}c_V I_z(V,A)
 -\sum_{C\in\mathscr C_p\setminus\{A\}}m_C I_z(C,A).
} \tag{BTR}
\]
No horizontal divisor is merged or discarded. If $q_A(z):=Q|_A(z)$ is finite with ramification index $e_z^Q$, then $\rho_A(z)=e_z^Q-1$. If $q_A(z)=\infty$ with pole order $n_z$, then $\rho_A(z)=-(n_z+1)$; pole points are therefore visible even though they are not terms of finite-$Q$ RH-p.

Separate $D_0$ in (BTR) by defining the fully retained residual
\[
\Gamma_A(z)=\sum_{D\ne D_0} k_D I_z(D,A)
-\sum_E(q_E+1)I_z(E,A)+\sum_Vc_V I_z(V,A)
-\sum_{C\ne A}m_C I_z(C,A).
\]
For every normalized branch $b$ of $D_0$ over $p$, summing only over its incidences with the fixed $A$ gives
\[
\boxed{
\sum_{z\in Z_A(b)}\rho_A(z)
=k_{D_0}\!\left(e_b-\sum_{A'\ne A}\iota_b(A')
                    -\sum_Vm_V\iota_b(V)\right)
 +\sum_{z\in Z_A(b)}\Gamma_A(z).
} \tag{BTR-b}
\]
Equivalently, its finite-$Q$ ramification is
\[
\boxed{
\sum_{\substack{z\in Z_A(b)\\q_A(z)\ne\infty}}(e_z^Q-1)
=k_{D_0}\iota_b(A)+\sum_{z\in Z_A(b)}\Gamma_A(z)
 +\sum_{\substack{z\in Z_A(b)\\q_A(z)=\infty}}(n_z+1).
} \tag{BTR-b-fin}
\]

## Companion equations for vertical-only contact

The finite-$Q$ identity for $A$ alone cannot assign a vertical-only branch
to an affine ramification point. Its contact remains visible in the same
source's vertical component equations. For each $V\in\mathcal V_p$, the
reviewed component identity (VS), with $D_0$ separated but every other
term retained, is
\[
\boxed{
k_{D_0}\sum_{\substack{b\in\widetilde D_0\\P(b)=p}}\iota_b(V)
+\sum_{D\ne D_0}k_D(D\cdot V)
-\sum_E(q_E+1)(E\cdot V)
+\sum_{W\in\mathcal V_p}c_W(W\cdot V)
=2p_a(V)-2-V^2.
} \tag{VS-V}
\]
Here $D_0\cdot V=\sum_{b:P(b)=p}\iota_b(V)$, branch by branch. The complete
fibre relation also remains
\[
m_VV^2
=-\sum_{\substack{W\in\mathcal V_p\\W\ne V}}m_W(W\cdot V)
-\sum_{A'\in\mathcal A_p}(A'\cdot V). \tag{FR-V}
\]
Equations (C), (BTR-b-fin), (VS-V), and (FR-V) are the coupled
same-source incidence relation: an affine contact enters the selected
$q_A$ ledger through $\iota_b(A)$; a vertical-only contact enters (VS-V)
through its actual $\iota_b(V)$; and an $A\cap V$ point occurs in both the
affine correction $(c_V-m_V)I_z(V,A)$ and the complete fibre relation.
No $c_V$ is eliminated and no branch is reassigned.

Thus the finite-$Q$ ramification on $A$ receives exactly the $D_0$ contact assigned to $A$, plus every other horizontal, vertical, pole, and fibre-intersection correction. If $b$ is vertical-only, $Z_A(b)=\varnothing$ and $\iota_b(A)=0$: (BTR-b) records no finite-$Q$ contribution for this selected $A$, while (C) retains its full contact in the vertical terms. At $z\in A\cap V$, (BTR) contains the net vertical/fibre term $(c_V-m_V)I_z(V,A)$, with all other $C\ne A$ still present. These statements also cover a $D_0$ branch incident to $A\cap V$; no contact is assigned twice or dropped.

## Component check, scope, and first gap

For the same fixed $A$, sum (BTR) over every boundary point of $A$, not just points on $D_0$. Since $dP\wedge dQ=dx\wedge dy$, $q_A$ is nonconstant and $dq_A$ is nowhere zero on $A\cap\mathbb A^2$; hence finite-$Q$ ramification is supported on the boundary. The left side is the finite-$Q$ ramification sum minus $\sum_{q_A(z)=\infty}(n_z+1)$. The identity is consistent with (RH-p): the pole correction is $d_A+r_A$, where $d_A=\deg q_A$ and $r_A=\#q_A^{-1}(\infty)$. This is a componentwise check of the local transfer, not a new bound from a weighted RH sum. It also confirms that finite ramification at points not incident to $D_0$ stays in the complete component ledger.

The adapter is source-valid because it is the restriction of the complete relative-canonical divisor of the same polynomial Keller pair, followed by adjunction on its multiplicity-one affine fibre component. It refines the unlabelled contact split (5): it specifies exactly which finite-$Q$ ramification point can receive an affine contact and which corrections remain. It does not control the residual $\Gamma_A$. In particular, (C-A) is not a bound on $e_b$, and a vertical-only branch cannot be transferred to $R_A$ without another theorem. No source-uniform bound on $k_{D_0}$, no sign exclusion, and no JC2 conclusion follows.

- **Consumer:** UFC_SIGN, as a branchwise adapter from one preselected affine component's $P|_{D_0}$ contact to its finite-$Q$ ramification.
- **Exact first gap:** bound or otherwise control the complete same-source residual $\Gamma_A$, together with the contacts of branches carried by other affine or vertical components.
- **Control:** vertical-only branches contribute zero to this selected component's contact term; at $A\cap V$, the exact correction is $(c_V-m_V)I_z(V,A)$. No branch is dropped, but these terms are not known to have a sign.
- **Cheap falsifier of an uncorrected bridge:** any proposed identity that assigns all of $e_b$ to one affine $R_A$, omits the other terms in (C-A), or treats $A\cap V$ as only a $c_V$-term contradicts (BTR-b-fin)'s exact incidence formula. This tests that bridge's stated form, not a theorem with extra hypotheses.
- **Next test:** for one actual source and one critical $p$, freeze the selector $A=\sigma(p)$, then tabulate every $b$, every $A'$, every $V$, every horizontal $D,E$, and every finite or pole point of $q_A$; seek a source-specific estimate on $\Gamma_A$.
- **Non-claims:** no actual-source example with positive gradient order, no arbitrary realization of the coefficients, and no bound on the residual.

## Provenance and disposition

The exact working-tree source inputs, base commit, scope, and SHA256 hashes are recorded in [freeze.json](freeze.json). The result uses no rational control, weighted RH bound, or rational linear elimination. Only this new package directory is owned; no authority file, PLAN, or proof graph was edited. No commit or push was made. This proof has not yet received an independent review in this package.
