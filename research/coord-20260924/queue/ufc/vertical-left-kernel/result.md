# UFC vertical-column left kernel and marked-contact projection

24 September 2026. **PROVED checkpoint / NO-GO for a new bound from the
listed identities alone; actual-source residual remains OPEN.**

## Exact source, claim, and scope

Use the same actual polynomial Keller pair, smooth projective model, complete
relative-canonical divisor identity (LC), and critical finite value p as in
the reviewed vertical-specialization packet. The tested claim is that
vertical-column annihilators, the component equations (VS), contact
decomposition (5), and the affine-component identities (RH-p) by themselves
force a new source-uniform estimate on k_D0 beyond (6).

The results below are conditional on the model and (LC) conventions of that
packet. They do not assume that the complete fibre is reduced or connected.
They do not use the separate rational strong-common control.
The no-go below concerns rational linear combinations and the stated scalar
identities; it does not exclude additional congruence consequences from the
integrality of the actual c_V or further source geometry. It is not a formal
non-implication result for every nonlinear use of the same equalities.

## Exact annihilator on each connected support block

Let the support components of F_p be C_i, with multiplicities m_i>0, and
write G=(C_i·C_j) for the full intersection matrix. In the actual source the
affine closures A have m_A=1: dP is nowhere zero on U, so P-p cuts a smooth,
reduced divisor there. The boundary multiplicities m_V are retained without
any reducedness assumption.

Split the support into connected blocks B using the graph whose vertices are
the C_i and whose edges are the pairs with C_i·C_j>0. This avoids assuming
connectedness of the complete fibre. Distinct blocks have zero mutual
intersection, so G and the vertical-column system split blockwise.

For every component C_i of F_p, F_p·C_i=0. Thus Gm=0. Put
g_ij=C_i·C_j≥0 for i≠j. On one connected block, for x_i=m_i z_i,
\[
x^{\mathsf T}Gx
=-\sum_{i<j}g_{ij}m_im_j(z_i-z_j)^2.
\]
This follows by substituting Gm=0 into the diagonal entries. Connectedness of
the block then gives
\[
\ker G_B=\mathbb Q\,m_B,\qquad \operatorname{rank}G_B=|B|-1.
\]
This proof allows arbitrary positive fibre multiplicities.

Write a_B=#(A-components in B) and v_B=#(vertical components in B).
The left annihilator is
\[
L_B=\{\lambda\in\mathbb Q^B:
       \sum_{C\in B}\lambda_C(C\cdot V)=0
       \text{ for every vertical }V\in B\}.
\]

* If a_B>0, the principal vertical block G_VV is negative definite. Indeed,
  a vector supported on V with zero quadratic form must have x_i/m_i
  constant across the connected graph, and its zero A-coordinates force it
  to vanish. Hence G_VV is invertible, the columns G_{*,V} are independent,
  and dim L_B=a_B.
* In the ordering B=A⊔V, set
  \[
  B_0=-G_{VV}^{-1}G_{VA}.
  \]
  An explicit basis, indexed by A∈A_B, is
  \[
  \lambda^{(A)}=(e_A,B_0e_A).
  \]
  Equivalently, its A-coordinates are the corresponding standard basis
  vector and its V-coordinates are −G_VV^{-1}G_VA e_A. If V is empty, this
  says simply L_B=Q^{A_B}.
* If a_B=0, all columns in the block are vertical. Their rank is v_B−1 and
  \(L_B=\mathbb Q\,m_B\), of dimension one.

Therefore the exact dimension for the possibly disconnected complete fibre
is
\[
\dim L=\sum_{B:a_B>0}a_B+\#\{B:a_B=0\}.
\]
For a connected complete fibre with at least one affine component this is
exactly a. The blockwise statement is the one used here; no connectedness
claim about an actual Keller fibre is needed. Since P-p is a nonconstant
polynomial over C, its affine zero set is nonempty, but a boundary-only
connected block is not excluded by this argument.

## All vertical-cancelling identities

For any horizontal boundary curve T, define its intersection vectors
h_A(T)=(T·A) and h_V(T)=(T·V) on one block. Also put
\[
s_C=2p_a(C)-2-C^2,\qquad
H_C=\sum_D k_D(D\cdot C)-\sum_E(q_E+1)(E\cdot C),
\]
where both sums retain every horizontal finite-valued D and every Q-pole E.
The component equations are H+G_{*,V}c=s.

On a block with a_B>0, the annihilator vectors are λ(x)=(x,B_0x), for
arbitrary x∈Q^{A_B}. Define
\[
\bar h(T)=h_A(T)+B_0^{\mathsf T}h_V(T),\qquad
\bar s=s_A+B_0^{\mathsf T}s_V.
\]
Multiplying (VS) by λ(x) cancels every c_V. Since x is arbitrary, the
complete set of linear consequences of (VS) that eliminate those vertical
coefficients is the vector identity
\[
\boxed{\ \sum_D k_D\bar h(D)-\sum_E(q_E+1)\bar h(E)=\bar s.\ }\tag{8}
\]
No horizontal mark was removed. For a boundary-only block the sole
vertical-cancelling equation is m_B^{\mathsf T}H_B=m_B^{\mathsf T}s_B.
Equivalently, these are exactly the compatibility equations for the formal
linear system in c over Q or R; no other rational linear equation in H−s
survives elimination.

The fibre relation gives B_0 1_A=m_V. Thus
\[
1_A^{\mathsf T}\bar h(T)
=\sum_A(T\cdot A)+\sum_Vm_V(T\cdot V)=T\cdot F_B.
\]
Also λ(1_A)=m_B, since every affine multiplicity is one. Summing (8) over
the affine coordinates and then over blocks is exactly the multiplicity
weighted identity (6). If there is one connected block, the sum over its
coordinates is (6).

For D0, let h_C(D0)=D0·C, summed branchwise over the normalization of D0.
Formula (5) says, for each branch b over p,
\[
e_b=\sum_A\iota_b(D0,A)+\sum_Vm_V\iota_b(D0,V).
\]
Consequently 1_A^T \bar h(D0)=D0·F_B on a block, and the sum over blocks is
the degree of P|D0. The extra annihilators have a precise criterion for
seeing D0 beyond this total. Modulo the fibre vector, they are the
zero-sum x with 1_A^T x=0; such an x has a nonzero D0 coefficient exactly
when \bar h(D0) is nonconstant across the affine coordinates. If
\bar h_{A_i}(D0)≠\bar h_{A_j}(D0), take x=e_{A_i}−e_{A_j}. Equation (8) then
contains the nonzero term
\[
k_{D0}\bigl(\bar h_{A_i}(D0)-\bar h_{A_j}(D0)\bigr),
\]
while retaining every other D and E. If \bar h(D0) is constant, every
zero-sum annihilator has zero D0 coefficient; if a_B=1, there are no extra
annihilators at all.

For each affine A, write R_A for the finite-valued boundary ramification
sum in (RH-p), and δ_A=p_a(A)−g_A. Then (RH-p) rewrites the affine
adjunction term as
\[
s_A=R_A-d_A-r_A+2\delta_A-A^2.
\]
Substitution in (8) gives the requested combination with the actual
affine-component RH-p data. In the two-coordinate example above its right
side is
\[
\bigl(R_{A_i}-d_{A_i}-r_{A_i}+2\delta_{A_i}-A_i^2\bigr)
-\bigl(R_{A_j}-d_{A_j}-r_{A_j}+2\delta_{A_j}-A_j^2\bigr)
+(B_0^{\mathsf T}s_V)_{A_i}-(B_0^{\mathsf T}s_V)_{A_j}.
\]
This is an exact source-valid identity when the stated nonconstant-contact
condition holds. It is a difference of already-given component equations
(VS), with their genus terms rewritten using (RH-p); it supplies no bound
unless its remaining horizontal and adjunction residual is controlled.

## No-go scope and exact missing input

Equation (8) is the full left-kernel projection: any linear combination of
(VS) that cancels all vertical coefficients is λ(x) for some x, and is
exactly the corresponding linear combination of (8). The RH-p substitution
replaces 2g_A−2 by R_A−d_A−r_A; it adds no equation involving the projected
D0 contact vector. Formula (5) gives the branchwise decomposition of e_b,
but the packet does not identify those P|D0 contact summands with specified
finite-Q ramification summands in R_A, nor does it bound branches supported
only on vertical components.

More explicitly, isolating D0 in (8) leaves
\[
k_{D0}\bar h(D0)
=\bar s-\sum_{D\ne D0}k_D\bar h(D)+\sum_E(q_E+1)\bar h(E).
\tag{9}
\]
Neither (5) nor (RH-p) bounds the right side of (9), and neither gives a
branchwise comparison between its D0 denominator and the Q-ramification
budget. A nonzero zero-sum projection can therefore produce a new-looking
identity with a D0 term, but not a source-uniform estimate from these
identities alone. If the projection vanishes, only the fibre-weighted
combination sees D0 within that affine-containing block. This is a no-go for the specific inference from
(VS), (5), and (RH-p), not a no-go for an additional local theorem on an
actual source.

**Matrix-only illustration (not a Keller source).** In the connected chain
A1−V−A2, order the rows as (A1,A2,V), take
\[
G=\begin{pmatrix}-1&0&1\\0&-1&1\\1&1&-2\end{pmatrix},\quad
m=(1,1,1).
\]
The vertical annihilator has basis (1,0,1/2),(0,1,1/2), whose sum is m.
An abstract contact vector h(D0)=(2,0,0) satisfies m·h=2, while the extra
vector (1,−1,0) pairs with h to 2. Thus extra annihilators can see
distribution beyond the total (6); this matrix/contact data is not asserted
to arise from any surface, polynomial pair, (LC), or RH-p realization.

## Package disposition

- **Result:** proved blockwise annihilator rank and basis; exact
  vertical-cancelling projection (8); no-go only for deriving a new bound
  from the stated identities without an added source adapter.
- **Claim/control:** the UFC_SIGN vertical-specialization implication, using
  the reviewed (VS), (5), and (RH-p) packet. The rational strong-common
  numerical control was not used.
- **Consumer:** UFC_SIGN; no status or allocation file is edited here.
- **First remaining gap:** a source-valid, branch-labelled relation from
  P|D0 contacts (including V-only contacts and A∩V corrections) to the
  finite-Q ramification points in RH-p, or an independent uniform bound on
  the projected residual in (9) for the same actual source.
- **Cheap falsifier of a proposed direct bridge:** audit one actual critical
  fibre branch by branch. A branch whose terms in (5) lie only on V cannot
  be assigned to an affine RH-p summand without an additional transfer
  formula. This check tests a proposed bridge, not the source-level no-go.
- **Next test:** for one actual source and critical p, tabulate every
  normalized D0 branch against all A and V components and all finite/pole
  boundary marks on each normalization of A; derive the local correction
  at every A∩V point before summing.
- **Sharpness/wall:** UFC_SIGN remains L3; wall unknown. This result narrows
  the algebraic elimination to an a-dimensional projected system per
  affine-containing block but does not reduce the source class or close the
  uniform residual.
- **Non-claims:** no actual-source connectedness theorem, no realization of
  the matrix-only illustration, no bound on k_D0 or c_V, and no UFC-sign or
  JC2 conclusion.
