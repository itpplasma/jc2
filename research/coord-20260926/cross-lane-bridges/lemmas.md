# Exact bridges for the non-W16 lanes

26 September 2026. Initial source snapshot: 4d967f008699ed1548b17e5db8da5bc41682c136.
AUTHOR PROOFS; independent mathematical review required. No graph promotion or novelty claim.
These lemmas are conditional tools, not an exclusion of every Keller source. Their source-admission and global-coverage obligations are specified in the path documents. Preserve the original P,Q and all finite, singular and infinity data. A universally quantified hypothetical source does not need to be constructed numerically before these arguments can be used.

## L1. The normalization correction has a sign and a conductor-certified finite computation

Let O be a reduced pure one-dimensional local complex curve ring, with finite semilocal normalization B, finite delta=length(B/O), and branches B_b=C[[t_b]] after completion. Let I=(f_1,...,f_s) be a finite-colength ideal. Write m_b=min_j ord_b(f_j); all are finite. The conductor is cB=direct_sum t_b^(c_b) B_b. Lengths are complex dimensions; all branches over this ONE point are included.

Then

    length(O/I) = sum_b m_b - length(I/hO),
    -delta <= kappa(I):=length(O/I)-sum_b m_b <= 0,                 (L1)

where h is any generic constant linear combination of the f_j having order m_b on every branch. Such an h exists: failure to have the minimal leading order on one branch is a proper linear hyperplane in C^s, and finitely many such hyperplanes do not cover C^s. Thus h is a nonzerodivisor and hB=IB.

Proof. Apply multiplication by h to 0 -> O -> B -> C=B/O -> 0. The snake sequence gives

    0 -> C[h] -> O/hO -> B/hB -> C/hC -> 0.

Multiplication by h on the finite-dimensional space C has equally large kernel and cokernel. Consequently length(O/hO)=length(B/hB)=sum_b m_b. Since hO is contained in I, the exact sequence

    0 -> I/hO -> O/hO -> O/I -> 0

proves the equality in (L1). Moreover I is contained in hB, so division by h embeds I/hO into B/O. Its length lies between zero and delta, proving both bounds. No Gorenstein hypothesis is used. For a principal ideal the correction is zero. This proof does not assign the correction to a particular retained/missing divisor.

The existing marked-ideal formula

    kappa(I)=length((IB intersect O)/I)-length(C/IC)

therefore agrees with a NONPOSITIVE quantity under these hypotheses. It should not be treated as a free signed scalar. Conversely this sign does not sign the complete m7 residual T_iB: branch incidence and all infinity terms still have to be included.

A complete finite computation is available without a guessed jet cutoff. Because cB is contained in O,

    T := direct_sum t_b^(m_b+c_b) B_b = h cB is contained in I.

Work in B/T. The image O_T is the inverse image of O/cB under B/T -> B/cB. Form I_T as the span of products of the images of f_j with a complete basis of O_T. Then

    length(O/I)=dim(O_T)-dim(I_T).

This is exact because T is contained in I and O. Required input: the actual normalized branches, conductor, the subalgebra O/cB, and the full generator expansions up to the DERIVED orders m_b+c_b. Arbitrary unrelated jets do not supply these data. For a parameter family, every conductor or leading-order jump needs its own stratum.

Controls. For C[[t^2,t^3]], delta=1: I=(t^2,t^3) gives length 1, sum m=2, kappa=-1; I=(t^2) gives kappa=0. For C[[t^3,t^4,t^5]], delta=2: its maximal ideal gives kappa=-2, while a principal ideal again gives zero. For the node {(f,g):f(0)=g(0)}, delta=1, I=(t on branch 1,u on branch 2) gives kappa=-1. These distinguish singular-ring length from normalization length, without pretending the formal controls are Keller sources.

Existing owner: ROW8C_GEOMETRY/m7-singular-marked-conductor, especially actual-normalized-local-ring, component-resolved-allocation, and dualizing-embedding-length. First review the universal lemma, then derive its hypotheses from the arbitrary actual marked curve. The remaining global task is an upper bound on the COMPLETE T_iB, not a fresh proof of this local formula.

## L2. A complete affine node/cofactor record for the m9 pullback

Fix a polynomial Keller pair F=(P,Q) on the original A2, J(P,Q)=kappa != 0. Put

    g(U,V)=V^2-U(U+1)^2,
    G=g(P,Q)=product_i h_i,  C_i=G/h_i,
    Gamma^nu=A1_z, U=z^2, V=z(z^2+1).

The only affine singularity of Gamma is its ordinary node (-1,0), with normalized points z=+i and z=-i. Since F is etale, G is reduced, every affine singularity of G is an ordinary node over (-1,0), and there are no triple points or affine cusps. This follows either from the formal inverse at every source point or etale base change. Normalization commutes with etale base change: the normalization of G=0 is the etale base change of Gamma^nu. Thus each normalized component B_i^nu -> A1_z is etale and nonconstant. It need not be finite or proper.

Primary reference for the base-change step: Stacks Project, tag 03GV (normalization commutes with smooth base change), read through tag 081J on 26 September 2026. Its use here is only an etale base change of a reduced finite-type complex curve. Alternatively the formal inverse directly proves the local node statements; the normalized base change is finite birational and normal, giving the normalization. No theorem about a different surface is imported.

Let bar B_i be the smooth projective completion and n_i the degree of bar B_i -> P1_z. Let D_i(a) be the SUM OF RAMIFICATION INDICES of omitted points of bar B_i\B_i^nu above a in C. Since every retained point is unramified, the complete affine normalized fibre has n_i-D_i(a) points. n=sum n_i is a generic retained count over Gamma, NOT automatically the plane degree mu.

Define N_ij to count source nodes whose +i normalized branch lies on B_i and whose -i branch lies on B_j. Self-nodes are the diagonal entries N_ii. Every node has exactly two branches, so

    sum_j N_ij = n_i-D_i(+i),
    sum_j N_ji = n_i-D_i(-i),
    N_nodes = sum_ij N_ij,
    sum_i D_i(+i)=sum_i D_i(-i).                            (L2a)

At an inter-component node h_i,h_j have simple transverse branches; C_i|B_i has a simple zero there. At a self-node of h_i, C_i is a unit on BOTH branches. Hence

    degree div_aff(C_i|B_i^nu)
      = sum_(j!=i)(N_ij+N_ji)
      = -sum_(b in bar B_i\B_i^nu) ord_b(C_i).             (L2b)

The final sum includes ends above FINITE z-values as well as z=infinity. Do not replace it by only the outermost infinity places. The total affine delta invariant of G is N_nodes, whereas the cofactor zero total is 2*(N_nodes-sum_i N_ii). Confusing self-nodes with intersections between distinct global factors loses exactly this information.

Proof of the cofactor differential identity. On B_i^nu set eta_i=dx/(h_i)_y=-dy/(h_i)_x as a rational differential. The full Jacobian gives

    C_i J(P,h_i)=2 kappa Q.

Since dP=J(P,h_i) eta_i and P=z^2, Q=z(z^2+1), cancellation as rational differentials gives

    kappa eta_i = C_i dz/(z^2+1).                         (L2c)

The equality is rational and therefore remains valid across the cancelled finite set. It is consistent with simple poles at the two branches of a self-node and regularity at a smooth component crossing. For one self-node the two residues cancel because the same C_i value occurs at the same source point.

Exact source control: F=(x,y). Then G is irreducible, N_11=1, C_1=1, and the cofactor has NO affine zero although G has one node. This falsifies any repair that counts every node as an inter-component cofactor zero. Separate control: identity pullback of the two coordinate axes has one inter-component node and one cofactor zero on each branch; it calibrates the local crossing formula, not an m9 source realization.

A usable obstruction certificate from this record is conditional on an ACTUALLY DERIVED allowed incidence relation E. For nonnegative N_ij supported on E, rows r_i and columns c_j in (L2a) necessarily satisfy, for every subset I of row labels,

    sum_(i in I) r_i <= sum_(j in E(I)) c_j.              (L2d)

Proof: sum the corresponding N_ij and bound by complete column sums. Thus a source-derived violation of (L2d), or incompatibility with the exact cofactor budgets (L2b), excludes that source class. With all edges allowed and only equal total margins, these counts give no contradiction. Missing-prime disjointness does NOT prohibit edges between retained components; any forbidden edge needs its own original-source proof. No N_ij, n_i, or omitted-place divisor is assigned independently of the same P,Q.

Existing owners: ROW8C_GEOMETRY/m9-joint-source-graph/cofactor-coupling, m9-all-source-obstruction/nodal-monodromy, and m9-factor-cofactor-exact-j/coefficient-table-constraint. The new task is the source-derived forbidden edge/budget or full-field obstruction, not another census of compatible matrices.

## L3. The area differential supplies a complete, not residue-only, m9 test

For any polynomial Keller pair, theta=P dQ-kappa x dy is a closed polynomial one-form. It has a polynomial primitive K: integrate the dx coefficient, then the remaining y-only dy coefficient. On every normalized component in L2,

    P dQ = d(3 z^5/5+z^3/3),
    kappa x dy = d(3 z^5/5+z^3/3-K|B_i^nu).              (L3)

Thus x dy is rationally exact on EACH complete normalized component field, not just residue-free on selected boundary branches. This retains the same source embedding and the same polynomial primitive.

Use the pole-bounded exactness lemma in connector-global-bridges/architecture-fallbacks.md C1: if omega=x dy and D_omega=sum max(-ord_b omega-1,0)b over ALL poles, exactness is membership in d L(D_omega). A complete Riemann-Roch basis and exact inconsistency certificate refute a proposed source profile; a found primitive only defeats this particular obstruction. Zero residues alone do not decide exactness at positive genus. A complete source theorem must force nonexactness for at least one actual component of each residual class; L3 itself supplies no such producer.

Control: x=z,y=1/z gives x dy=-dz/z, which is not exact. It is a curve control, not an m9 Keller source. Polynomial graph curves give exact area forms and prevent claiming universal nonexactness from mere existence of a curve.

## L4. Orbit joining has an explicit cost threshold

Let Omega be the FULL fixed finite source-sheet set of size N. Let H0 be its admitted initial subgroup, with r orbits. Add permutations sigma_1,...,sigma_s. Set ind(sigma)=N-number_of_cycles(sigma), including fixed cycles. If the generated final action has r_final orbits, then

    r-r_final <= sum_j ind(sigma_j).                     (L4)

Proof. Decompose each cycle of length l into l-1 transpositions. Each transposition can merge at most two current orbits, decreasing their number by at most one. Start from the r H0-orbits and add all these transpositions. Their union generates the same orbit equivalence relation as H0 and the original permutations; this proves the inequality, without assuming independence or disjoint supports.

If an actual source forces a transitive final action, any independently source-derived upper bound

    sum_j ind(sigma_j) < r-1

is a contradiction. This is the exact conditional charge consumer for the full-sheet version of Row8c topology. The useful new theorem is the upper bound from the prescribed source tubes AND the generation/admission statement. Neither is supplied by L4.

A protected subset cannot replace Omega unless its invariance under EVERY relevant transported factor is proved and the induced action is precisely defined. Example: (1 3)(2 4) on four sheets does not act on {1,2}. It cannot be charged as a permutation of that two-point core. Matching lift endpoints proves only equality of a permutation action, not equality of paths or the required isotopy class. Retain kernel winding and inactive punctures when deriving the factors.

Existing owners: ROW8C_TOPOLOGY/full-core-charge and marked-braid; G14/unequal-fold-consumer/separate-lassos can use the same inequality only with its own complete action. No topology-to-historical-central-gate transfer is automatic.

## L5. If a linear source separator fails, retain decomposability

Suppose ACTUAL source hypotheses provide complete finite-dimensional coefficient spaces

    P=p0+sum_i a_i p_i, Q=q0+sum_j b_j q_j.

Use any necessary nonlinear source equations and nonvanishing parameters as well. Let a0=b0=1 and z_ij=a_i b_j. The COMPLETE Jacobian coefficient map becomes linear in Z:

    L(Z)=sum_ij z_ij J(p_i,q_j).

With z00=1, the rank-one equations (all 2x2 minors) are equivalent to z_ij=z_i0 z_0j, hence exactly to the original two coefficient vectors. Therefore the simultaneous polynomial system

    L(Z)=kappa, all 2x2 minors=0, z00=1,
    original source equations in z_i0,z_0j,
    v*kappa*product(explicit_required_nonzero_factors)=1

is an EXACT finite-support feasibility problem. Include only genuinely nonzero factors in the last saturation. It is not universal until the support spaces and their family coverage have been derived from the original source.

A linear functional ell with ell(L(Z))=0 on the whole necessary linear space and ell(1)!=0 is an immediate exclusion. If 1 belongs to the linear image, that does not construct P,Q: the preimage may contain no rank-one matrix. The fallback is the minors plus the full equations, not a larger arbitrary degree box. Conversely an exact point of this entire source-admitted system can be decoded and checked, whereas a point of a necessary relaxation alone is only a control.

Control: the identity linear map on 2x2 matrices has the identity matrix in its image, but no rank-one preimage of that matrix. Its prescribed four entries plus determinant zero are inconsistent. This is a linear-algebra countercontrol, not a claimed Keller-source family.

Existing owners: UFC/paired-section-admission/cluster-jacobian-separator; B0/rns-polynomial-extension/coefficient-coupling; G14/critical-value-global/whole-pair-constraint. Derive finite supports or a uniform module version before running this as a global exclusion. The first failed support/parameter hypothesis must be recorded, not assumed.

## Scope and review

L1 is new author narrowing of a specific local correction, not a sign theorem for all of m7. L2-L3 are necessary restrictions on an arbitrary actual affine Keller pullback and exact conditional consumers, not an m9 exclusion. L4-L5 are proved conditional tools and do not create the source budgets, complete actions, or finite support bounds they need. Review these claims independently; symbolic examples corroborate identities only. The live graph remains authoritative.
