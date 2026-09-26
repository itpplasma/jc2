# Conditional simultaneous cap lattice for the nonprimitive (4,14) end

24 September 2026. Focused R6(c) source adapter. **AUTHOR-PROOF / CONDITIONAL**;
not independently reviewed and not an actual-source producer.

## Claim and exact scope

Let \(X=\mathbb A^2\hookrightarrow Y\to\mathbb A^2_{P,Q}\) be the finite
normalization of one original-plane Keller source. Assume the following
additional, simultaneous contract:

1. \(Y\) is smooth and \(Y\setminus X=M_1\sqcup M_2\), with each \(M_i\cong
   \mathbb A^1\), residue degree \(f_i=1\), and normal index \(e_i=2\).
2. The exact Q4 ledger has \(L=0\), hence \(e=4,c=2,J=2,I=2\) and
   \(\mu=9\). A single boundary-only compactification and one source level
   separate the two closures into disjoint marked corners. Both restrictions
   use the same target normalization parameter \(u\) and coefficient
   \(A_0(u)\).
3. The complete target end is the literal two-pair \((4,14)\) end with the
   actual cable recognition \(C=C_{(2,13)}(T(2,7))\). All source caps,
   retained tori, and companion pieces belong to one transitive degree-nine
   action \(\rho\); filling all actual source meridians gives the original
   \(S^3_{\mathrm{source}}\).

The statements below derive both cap maps and the shared companion edge
lattices from this one source and this one action. They do not apply a
one-prime theorem separately to \(M_1,M_2\).

The exact end parameters are

\[
(n_1,n_2)=(4,14),\quad (m,r,s)=(2,2,7),\quad \beta=-1,\quad a=13,
\]
\[
c_\infty=2g(C)=24,\qquad B=ma-c_\infty=2.
\]
Use positive target meridian/preferred longitude \((m_1,\ell_1)\) on the
outer cable torus. For each source corner, orient the positive complex normal
meridian as \(m_i\), and the source cap meridian as \(\lambda_i\), with the
Bridge B convention \(\lambda_i=d_i-b_i m_i\). The ordered target frame is
\((m_1,\ell_1)\); the ordered source frame is \((m_i,\lambda_i)\).

## One common target tube and the two peripheral maps

At corner \(i\), adjunction for the smooth source surface gives

\[
Q=u^{-14},\qquad P=u^{-4}\bigl(A_0(u)+u^{k_i}w_i^2\bigr),
\qquad k_i=2b_i+4+14-1=2b_i+17,
\]
where \(\overline M_i^2=-b_i\). Residue degree one identifies the two
zero-section parameters with the same \(u\); thus \(A_0\) is common. At a
sufficiently small fixed \(|u|\), the fourteen points over \(Q=u^{-14}\)
have distinct target \(P\)-values along the actual unibranch end. Take one
radius below their minimum separation. This is the actual branch-separation
construction in the reviewed Bridge B proof; it does not use coprimality of
4 and 14. Choose the same target tube coordinate

\[
(u,\eta)\longmapsto (u^{-4}(A_0(u)+\eta),u^{-14})
\]
at both corners. If a shrinking level is needed, choose one
\(\delta=c\epsilon^N\) with \(N>\max(k_1,k_2,0)\), and set
\(\rho_i=(\delta\epsilon^{-k_i})^{1/2}\). Both source radii shrink and both
components map to this same target tube. Choose one plumbing exhaustion that agrees
with the source exhaustion on both corners. Interpolating the two exhaustions with
one inward boundary vector field gives a single flow; its vector field vanishes
on both prescribed corners. Thus it fixes both source markings and introduces
no independent target twist.

Let \(h_\eta\) be the negative fixed-\(\eta\) \(u\)-turn. In the stated
orientation the local map gives

\[
\pi_i(m_i)=2m_1,\qquad
\pi_i(d_i)=-h_\eta+k_i m_1,
\]
so

\[
\pi_i(\lambda_i)=-h_\eta+17m_1.
\]
For the exact two-pair end, Bridge B's marked writhe identity is
\(c_\infty=w_Q-n_2+1\), hence \(w_Q=37\) and
\(h_\eta=\ell_1+(w_Q+n_1)m_1=\ell_1+41m_1\). Therefore, for **each**
corner in the same target frame,

\[
\boxed{\pi_i(m_i)=2m_1,\qquad
       \pi_i(\lambda_i)=-\ell_1-24m_1.}
\]

The integral boundary lattice of either actual missing torus is thus

\[
L_i=\langle 2m_1,-\ell_1-24m_1\rangle
   =\langle 2m_1,\ell_1\rangle.
\]
The map matrix in the ordered frames above is
\(\begin{pmatrix}2&-24\\0&-1\end{pmatrix}\), with determinant \(-2\).
The two source tori are distinct even though their image lattices coincide.
For \(g_i=\gcd(e_i,B)=2\), Bridge B's signed fibre calculation on each
actual missing orbit has \(N_i=e_i/g_i=1,A_i=B/g_i=+1\). Its primitive
lifted cable fibre is the distinct source class

\[
h_i=m_i-\lambda_i,\qquad \pi_i(h_i)=\ell_1+26m_1=h_C|_{T_1}.
\]

Thus both caps are regular signed fillings of order \(+1\); their source
meridians \(\lambda_1,\lambda_2\) remain separate filling slopes.

## Outer retained tori and the joint restoration equations

On the same nine sheets, let \(S_1,S_2\) be the two missing peripheral
orbits and \(R_1,\ldots,R_q\) all retained outer peripheral orbits. The
actual action must satisfy

\[
\rho(m_1)|_{S_i}=\sigma_i\text{ (a 2-cycle)},\qquad
\rho(\ell_1)|_{S_i}=\sigma_i^{-24}=1,
\]
and, on \(R_a\), \(\rho(m_1)=1\) with
\(\rho(\ell_1)|_{R_a}\) an \(f_a\)-cycle. Consequently

\[
\sum_a f_a=5,\qquad
L(R_a)=\langle m_1,f_a\ell_1\rangle.
\]
Orient each retained core \(R_a\) by the map to the positive target end.
Its positive meridian \(r_a\) restores it and maps to \(m_1\). Its preferred
longitude can differ from \(f_a\ell_1\) by an
integer meridian twist; that twist belongs to the actual source link data.

Let \(K_i\subset S^3_{\mathrm{source}}\) be the source link component whose
positive meridian is \(\lambda_i\), and orient it by the map to the positive
target end. Let \(\ell_i^s\) be its preferred longitude. Its actual framing
is an integer \(\nu_i\) defined by
\(m_i=\ell_i^s+\nu_i\lambda_i\). In the full link exterior the longitude
relation includes the other missing component:

\[
[\ell_i^s]=\operatorname{lk}(K_i,K_{3-i})[\lambda_{3-i}]
             +\sum_a\operatorname{lk}(K_i,R_a)[r_a].
\]
Apply the two boxed maps and the retained maps in
\(H_1(E(J))=\mathbb Z[m_1]\), where \([\ell_1]=0\). For each \(i\) this
gives the simultaneous, integral relation

\[
\boxed{2=-24\bigl(\nu_i+\operatorname{lk}(K_i,K_{3-i})\bigr)
          +\sum_a\operatorname{lk}(K_i,R_a).}
\]

The mutual linking term is required: filling the two \(\lambda_i\) on
separate imagined one-component source links would drop it. The actual source
filling is simultaneous along \(\lambda_1,\lambda_2,r_1,\ldots,r_q\).

## Shared splice edge and every companion torus

At the literal splice torus \(T_0\), use the positive meridian/preferred
longitude \((m_0,\ell_0)\) of the companion \(T(2,7)\). The reviewed cable
peripheral calculation gives

\[
\begin{array}{ll}
\text{in }H_1(C):&m_0=2m_1,\quad \ell_1=2\ell_0,\\
\text{cable fibre:}&h_C|_{T_1}=26m_1+\ell_1,
                      \quad h_C|_{T_0}=13m_0+2\ell_0,\\
\text{companion fibre:}&h_0|_{T_0}=14m_0+\ell_0.
\end{array}
\]
These are **homology** formulas on the cable side, not equalities of
nonabelian meridian words. The two fibre vectors have determinant
\(13\cdot1-2\cdot14=-15\); both slopes must be retained on every lift.

Here is the simultaneous edge-lattice presentation from the single action
\(\rho\). Put (P_0=\pi_1(T_0)=\langle m_0,\ell_0\rangle\). For each
orbit \(U\subset\{1,\ldots,9\}\) of the **actual** restricted action
\(\rho(P_0)\), define

\[
L_U=\ker\!\left(\mathbb Z^2\longrightarrow\operatorname{Sym}(U),
       (a,b)\longmapsto\rho(m_0)^a\rho(\ell_0)^b|_U\right).
\]

Choose an oriented column basis (B_U\) of this lattice in target
coordinates \((m_0,\ell_0)\); then \(|\det B_U|=|U|\). The same
\(L_U\) is the edge lattice on the cable cover and on the companion cover:
both maps come from the same amalgamated (P_0) subgroup in the one source
action. Let

\[
N_C(U)=\operatorname{ord}(\rho(13m_0+2\ell_0)|_U),\qquad
N_0(U)=\operatorname{ord}(\rho(14m_0+\ell_0)|_U).
\]

The two actual lifted fibres in the source edge basis are the columns of

\[
B_U^{-1}
 \begin{pmatrix}13N_C(U)&14N_0(U)\\2N_C(U)&N_0(U)\end{pmatrix}.
\]

This is integral by the definitions of the two orders. Its determinant has
absolute value
\(15N_C(U)N_0(U)/|U|\), the exact intersection of the lifted cable and
companion fibres on that edge torus. This retains the companion tori and
their marked maps; replacing them by their degrees would lose the shared
edge lattice.

For completeness, the cover incidence graph has cable vertices
\(\Omega/\rho(\pi_1(C))\), companion vertices
\(\Omega/\rho(\pi_1(E(T(2,7))))\), and edges the (P_0)-orbits \(U\), with
incidence determined by containment in those actual group orbits. The
source filling makes this graph a tree: collapsing each connected vertex
space gives a surjection from \(\pi_1(S^3)\) onto its free graph group.
There are one or two cable vertices containing the two marked missing
orbits. If distinct, a companion vertex can lie on the path between them;
if the same, that cable piece has two missing boundary tori. Therefore the
one-prime Bridge B star with a unique distinguished cable vertex and
one-boundary companion pieces is not the simultaneous conclusion. A cable
vertex with no missing outer orbit has only meridian-fixed sheets; filling
its retained outer tubes restores the actual solid-torus leaf, with
meridian \(m_0\) in its inner edge lattice. All remaining companion
boundaries keep their \(L_U\) and both fibre vectors above.

## First gap, provenance, and non-claims

The common smooth two-prime marked-collar contract is an **extra hypothesis**
here. The reviewed Q4 packet establishes the finite branch table and
nonnegative scalar counts only; it supplies no actual \(M_i\), smooth \(Y\),
common collar, degree-nine action, or completed source filling. The reviewed
I=2 scalar control has separate local germs but no global cover. Thus no
actual Q4 Keller source is known to satisfy this adapter. The reviewed
primitive two-prime Stein adapter assumes coprime end degrees; it does not
cover \(\gcd(4,14)=2\) or the splice determinant 15 above.

The first invalid bridge in an attempted proof is applying the one-prime
source/cap contract separately to each \(M_i\): the actual complement is
\(Y\setminus X=M_1\sqcup M_2\), and deleting only one prime does not give a
second original-plane Keller source. The formulas above bypass that splice
only under the explicitly simultaneous smooth-collar hypothesis. They do
not prove that the Q4 carrier has such a source, determine \(\rho\) or the
integers \(\nu_i\) and \(\operatorname{lk}(K_i,R_a)\), nor exclude a source.
An actual edge action is the next input for any filling obstruction.

Reviewed inputs:

- Bridge B proof/review: `research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/{proof.md,review-luna-20260922/review.md}`.
- Primitive two-prime adapter proof/review: `research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/{proof.md,review-luna-multi-20260921/review.md}`.
- Q4 source-count survivor and review: `research/coord-20260922/bp1-r6-q4-source-filter/{proof.md,review-luna-max/review.md}`.
- I=2 scalar control and review: `research/autonomous-20260923/r6-i2-sp-producer-low/{proof.md,review-luna/review.md}`.
- Prior failed Q3 two-prime filling packet/review: `research/coord-20260922/bp1-r6-two-prime-filling/{proof.md,review-luna-max/review.md}`.

No status, plan, graph, or route-ledger files are changed by this packet.
