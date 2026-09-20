# E/C0 continuation 02: complete-fibre capacity and the trace lattice

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean execution, or independent review is asserted.

Frozen new input: `01-all-order-trace-separation.md`, commit
`cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f`, blob
`01bcaa113def4654d3ff06f09a55c09bcb50853b`.
The source boundary theorem was reread at that commit in
`docs/normalization-boundary-budget.md`, blob
`dc3f4f7c8bb98e94d0b5b89971c089873f6771bb`.
Pre-write main: `7d94bfdceac039dd85b029c986a94c402009bbec`.
The comparison adds D0 continuation and E-SPECIAL's symmetry-lifting handoff;
it changes none of these inputs or E-GENERIC 01--03. No symmetry producer
or E-GENERIC vanishing statement is assumed.

## 1. Fixed objects and theorem

Fix the actual polynomial Keller map F=(P,Q), its source S=C[x,y], target
R=C[P,Q]=C[t,q], field degree mu, finite normalization X, original open U,
and complete missing image D. Use a legal INITIAL choice of P for which
D->A^1_t is finite; do not change P after fixing its generic curve. Write

    Delta(t,q) in C[t,q], monic in q, reduced,
    d=deg_q Delta,
    T=Tr_(Frac S/Frac R)(S).

Retain all missing components, including unramified ones. Write D_i for the
GLOBAL irreducible components of D. Its normalization is A^1_(tau_i), with
polynomial coordinate functions p_i(tau_i),q_i(tau_i), p_i nonconstant.
Put delta_i=deg p_i. For each missing component E_j above D_i use its
bijective affine-line normalization and the polynomial map

    psi_j: A^1_(w_j) -> A^1_(tau_i), degree f_j,
    e_j = divisorial ramification index,
    m_i = sum_(j->i) e_j f_j.                            (1)

These are the actual boundary-package data. The missing curves in X are
pairwise disjoint, their normalizations are bijective, and the local finite
fiber length at z=nu_j(w) is

    ell_j(w)=e_j k_j(w)+b_j(w),
    k_j(w)=ord_w(psi_j-psi_j(w)), b_j(w)>=0.              (2)

No smoothness of X or E_j is assumed. The b_j are the OWN-selected-branch
corrections of the recorded boundary theorem. We will not replace them by
cross-branch Hurwitz contributions or omit them.

Assume the Euler characteristic chi_gen of the COMPLETE original generic
P-fiber is negative. The E branch g>=2 implies this because

    chi_gen=2-2g-s<0,

where s is the number of ALL geometric punctures, finite omitted points
and Q-poles together.

Let a_1 be the target numerator ideal of packet 01. For d>=2 define

    V={N in C[t,q]: deg_q N<=d-3},
    L_tr=V intersect a_1.                               (3)

V=0 when d=2. Membership means exactly that N/Delta has an unrestricted
polynomial trace preimage in the one original S. It does not yet impose
E's stronger Riemann--Roch bounds on that preimage.

**Theorem CL (source capacity and lattice).** Under these hypotheses:

(a) At every finite target point v,

    mu = n(v)+sum_i r_i(v)m_i+epsilon(v),                (4)

where n(v)=#F^(-1)(v), r_i(v) is the number of normalization points of
D_i above v, and epsilon(v) is the sum of all b_j(w) at missing points
above v. In particular sum_i r_i(v)m_i<=mu.

(b) No finite t=c can have D_c={v} with EVERY analytic branch of D at v
unramified under t. A total collision with a ramified or singular branch
is not excluded by this statement.

(c) The following sequence of C[t]-modules is exact:

    0 -> L_tr -> V -> R/a_1 -> 0.                        (5)

Consequently L_tr is free of rank d-2 and

    length_(C[t])(V/L_tr)=iota(D),                       (6)

where iota(D) is the COMPLETE finite pairwise branch-intersection sum of
packet 01. If d>=3 and L_tr is written in an arbitrary C[t]-basis relative
to 1,q,...,q^(d-3), its determinant, up to C*, is

    product_(c in C) (t-c)^(iota_c(D)),                  (7)
    iota_c(D)=sum_(v in D, t(v)=c) iota_v(D).

The theorem is source-uniform. Part (c) depends on the author-level C0
trace theorem through packet 01. The capacity assertion (a), its corollary
(b), and the interpolation argument itself have the separate proofs below.

## 2. Complete point capacity, with residue degrees and every correction

A finite flat fiber of X->Y has total length mu. Its points in U have
length one, by etaleness. Every other point belongs to exactly one E_j;
pairwise disjointness and bijectivity of the boundary normalization ensure
that summing over w_j counts it once, not once per hypothetical local model.

Fix a normalization point tau of D_i over v. All points w with
psi_j(w)=tau map to v, and

    sum_(psi_j(w)=tau) k_j(w)=f_j.

This is the full degree of the polynomial psi_j, including critical
points and multiplicities. For this tau their e_j k_j contribution is
therefore e_j f_j. Summing over every j->i, then all r_i(v) points tau,
and finally including all b_j corrections gives (4).

This calculation uses branch COUNT r_i(v), not multiplicity of a chosen
linear projection and not the number of global components through v.
Self-intersections of one D_i give several summands. A cusp contributes one
normalization point but can contribute its own b_j correction. Every
unramified missing prime e_j=1 remains in m_i.

## 3. Exact Euler identity on each original fibre

For each c let

    r_i(c)=# {tau in A^1_(tau_i): p_i(tau)=c},
    epsilon_c=sum_(v in D_c) epsilon(v).

The original map over the complement of its complete nonproper locus is a
finite etale cover of degree mu. On the line t=c, outside the finite set
D_c, the number of points in every fiber is mu. Compactly supported Euler
integration for this quasi-finite algebraic map, followed by (4), gives

    chi(U_c)=mu*(1-#D_c)+sum_(v in D_c) n(v)
            =mu-sum_i r_i(c)m_i-epsilon_c.              (8)

This computes the Euler characteristic of the ORIGINAL affine fiber, not
of a finite-normalization fiber or an anonymous branched cover. For generic
c, r_i(c)=delta_i and all corrections vanish, so

    chi_gen=mu-sum_i delta_i m_i.                       (9)

The resulting exact jump identity is

    chi(U_c)-chi_gen
       =sum_i m_i*(delta_i-r_i(c))-epsilon_c.            (10)

Every term is from this same normalization. The first difference counts
ramification of the actual polynomial p_i; epsilon_c keeps the separate
finite-normalization correction. Formula (10) alone is NOT a positivity
or vanishing theorem for either term.

Infinity is not being suppressed: chi_gen is the Euler characteristic of
the whole affine generic curve, equal to 2-2g-s with ALL its omitted
points. Equation (8) uses the affine q-line and its complete finite fibers;
it does not assert that the source is proper over a tube meeting D.

## 4. The bad interpolation stratum is impossible on this source

Suppose D_c is a single point v and every analytic branch there is
unramified under t. Then every root of p_i(tau)-c is simple and maps to
v. Thus

    r_i(v)=delta_i for EVERY i.

Equation (4) gives

    sum_i delta_i m_i<=mu,

whereas (9) and chi_gen<0 give the strict opposite inequality. This proves
part (b), without invoking smooth-companion rigidity or assuming that a
selected branch controls the others.

In particular d=1 cannot occur under chi_gen<0: a monic degree-one equation
of D is a graph, and every slice would have exactly this forbidden form.
The proof does not rule out a one-point slice containing ramification of
p_i. The distinction is essential, including for cusps.

## 5. Formal interpolation through ALL singularities at a fixed value

This is the algebraic step that uses (b). Fix c and work over
B=C[[t-c]]. Since Delta is monic, Hensel factorization separates the
different points v=(c,alpha) of its closed fiber:

    Delta=product_v G_v,
    deg_q G_v=m_v, sum_v m_v=d.

The factors G_v reduce to (q-alpha)^(m_v). At each v use Weierstrass
preparation to retain all its irreducible formal curve branches:

    G_v=product_(i=1)^(r_v) f_(v,i),
    n_(v,i)=deg_q f_(v,i)>=1,
    m_v=sum_i n_(v,i).

Here n_(v,i) is exactly the local degree of t on that normalized branch.
This works also for a singular branch. There is no vertical branch because
D is finite over t.

Choose one branch of maximal degree N_v=max_i n_(v,i) and put

    H_v=G_v/f_(v,i_max),  h_v=deg_q H_v=m_v-N_v.

Packet 01's ideal contains H_v in the local ring: the other clusters are
units there. Consequently the point quotient

    Q_v=(R/a_1)^completed_at_v

is a quotient of B[q]/(H_v). If h_v=0 then H_v=1 and Q_v=0, including an
isolated unibranch cusp. No smoothing of that cusp is inferred.

For distinct alpha the H_v with positive degree are pairwise comaximal over
B, since their reductions have distinct roots. Chinese remainders and
monic polynomial division therefore show that

    direct_sum_v Q_v

is generated over B by polynomials of q-degree strictly less than

    H=sum_v h_v=d-sum_v N_v.                            (11)

If there are at least two points v then sum_v N_v>=2. If there is just one
point, the only way sum_v N_v could be one is for every branch to have
n_(v,i)=1, the stratum ruled out in Section 4. Therefore H<=d-2 in EVERY
fiber. The complete quotient over c is generated by

    1,q,...,q^(d-3).

This proves surjectivity of (5) after completion at every finite c. Its
cokernel is a finite C[t]-module because R/a_1 has finite length. Faithfully
flat completion (or Nakayama at each point of its support) makes that
cokernel zero globally. Its kernel is exactly V intersect a_1 by definition.
This proves (5).

All formal factors above are used only to prove algebraic module
surjectivity. No formal curve coordinate is claimed to be a global source
coordinate or a rational function in the original field.

## 6. Determinant and minimal common parameter factors

For d>=3, V is free with the stated d-2 generators. Its finite-colength
submodule L_tr is free of the same rank over the PID C[t]. Smith normal
form identifies the order of its determinant at t=c with the length of
(V/L_tr) at c. By (5) and packet 01 this length is iota_c(D), proving
(6)--(7). No numerical matrix is guessed and no rank genericity is assumed.

The MINIMAL COMMON SCALAR is a different invariant. Define h_sep(t) as the
monic generator of

    a_1 intersect C[t].                                (12)

For d>=3, the following are equivalent for a nonzero s in C[t]:

    s*q^ell/Delta has a polynomial source trace preimage
    for every 0<=ell<=d-3;
    s belongs to a_1;
    h_sep divides s.                                   (13)

The ell=0 condition proves necessity; ideal stability proves sufficiency.
At c the exponent of h_sep is the maximum, over v above c, of the
nilpotence index of t-c in O_v/(a_1)_v. Equivalently it is the largest
Smith exponent of V/L_tr at c. In contrast, iota_c in (7) is the SUM of
the Smith exponents. They must not be confused.

For all ordinary nodes, h_sep has one factor t-c per DISTINCT parameter
value containing a node, while (7) counts every node over that value. Higher
tangencies can increase a largest exponent. These are exact polynomial
trace conditions, not a claim about poles of the generic horizontal lift.

When d=2, (5) says R/a_1=0. Combined with the reviewed necessity of a finite
multibranch cycle for a nonproper Keller plane, this eliminates d=2 on the
present negative-Euler branch. That last use retains its independent
finite-cycle dependency; the lattice proof by itself only gives a_1=R.

## 7. Failure controls

**The target-only worst stratum really fails interpolation.** Take

    Delta=q(q-t)(q+t), d=3.

At the origin its separator ideal is (t,q)^2. Its quotient has C-basis
1,t,q. The low-degree numerator module V=C[t] cannot produce the q class.
All branches collide at t=0 and are unramified there. Thus a target-only
claim of (5) would be false. Part (b), derived from the actual source, is
exactly what removes this countercontrol. The three-line divisor is not
asserted to be a Keller nonproper locus.

**Nodes sharing a parameter:** two nodes with distinct q-coordinates give
two independent value conditions. The determinant has order two, while a
single factor t-c suffices as a common scalar. Counting only parameter
values would give the wrong determinant.

**Tangent pair:** q and q-t^m give a_1=(q,t^m). Their local quotient has
length m and t-nilpotence index m. A first-order zero of a scalar is not
sufficient when m>1.

**Unibranch singularity:** the separator quotient is zero, but ramification
n_(v,1)>1 still contributes to (11). It cannot be discarded from the degree
accounting merely because its point trace cokernel vanishes.

**Nonplane sources:** E-SPECIAL 05's literal-Jacobian-one control is a
Laurent cylinder. It is not used as evidence that a trace preimage belongs
to C[x,y], and its Euler characteristic is not silently replaced by one.
The capacity proof consumes the actual boundary package explicitly;
no arbitrary source is assigned that package by analogy.

## 8. What this does and does not remove from lane E

E-GENERIC 03's generic trace-image theorem gives all fractions N/Delta with
q-degree at most d-3 after allowing C(t) coefficients. The present theorem
identifies EXACTLY which polynomial numerators in that space have original
polynomial trace preimages, and computes the whole finite-parameter index.
This removes a specific source-section ambiguity rather than adding another
anonymous cover condition.

Let F_E be E-GENERIC 03's full pole-bounded dual space on the actual generic
curve. The smaller module

    M_E={Delta*Tr(f): f in F_E intersect C[x,y]}

is contained in L_tr. Equality is not proved here. An unrestricted
polynomial preimage furnished by L_tr need not obey the stronger finite
and infinity bounds defining F_E. Moreover, even equality M_E=L_tr would
not by itself annihilate the distinguished velocity functional. Those are
two separate statements, neither a consequence of determinant (7).

Thus the whole generic E parent remains OPEN. The exact trace-section
transition and its finite intersection index are now specified on one
source. The next source calculation must retain this transition rather
than cancel its parameter factors without a polynomial kernel lift.

## 9. Finite independent-review obligations

1. Audit (4) against the entire boundary package: disjoint missing curves,
   bijective normalizations, every residue degree f_j, and all b_j terms.
2. Rebuild the Euler integration (8) and generic formula (9), keeping the
   original affine fiber and every point of D_c.
3. Check the contradiction for a one-point all-unramified slice; do not
   promote it to exclusion of all one-point or singular slices.
4. Check the Hensel/Weierstrass branch degrees and the Chinese-remainder
   generation bound (11), including h_v=0.
5. Verify the passage from local surjectivity to (5), then determinant (7)
   and the distinct maximal-exponent assertion (12)--(13).
6. Replay the three-line interpolation failure, shared-parameter nodes,
   arbitrary tangency order, and a singular unibranch cluster.
7. Keep L_tr distinct from M_E and generic trace surjectivity distinct from
   vanishing of the distinguished E class. No E closure is certified here.

All new claims retain AUTHOR-PROOF status, including their dependence on
C0 packet 02. Shared dashboards and other lane files are untouched.