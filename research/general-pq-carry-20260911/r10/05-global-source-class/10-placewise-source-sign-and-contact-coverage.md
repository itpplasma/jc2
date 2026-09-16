# Placewise source sign: a missing boundary-to-contact implication

2026-09-15. Decision: FOLLOW THROUGH, then PIVOT from an existential
root-switching path to a place-preserving global boundary invariant.
Status: AUTHOR PROOF of the statements below; independent review pending.
No universal H9/H10 or JC2 promotion.

Continuation starts at this branch's head
100fd46da259374ca5e403d0715490b5dd5f6b88. Current main is still
2eee20e8262c66033c8242ba76061f175d71436d. Read AGENTS.md, PLAN.md,
docs/target.md, own 06a/06b, and R10-03's radial replacement at
worker/r10-03-review-r9-03-boundaries-20260915,
e7fce1c6f4705cfe87b23a0ee20028362b301204,
research/general-pq-carry-20260911/r10/03-review-r9-03-boundaries/
002-radial-boundary-replacement-proof.md.
R10-11's horizontal-idempotent classification was also inspected at
2fc2ec46204875a37f49098d499a8f7d5f37c8cb; it is not used as a theorem here.
Only the existing R10-05 branch is written.

## 1. Exact signed boundary order

Work over an algebraically closed characteristic-zero field k containing
the generic P-value. Let an actual chart pair satisfy

    J_(u,t)(F,G)=C*t^(T-1), C!=0, T an integer.

On a component of F=p assume t is nonconstant and F_u is nonzero as a
function. Let s be a normalized uniformizer at a place above t=infinity,
with ord_s(t)=-b, b>=1. Define

    j_s=-ord_s(F_u)-b*T.                                 (1)

Every order here is on this ONE normalized curve, not an independently
chosen initial form. The exact relative differential identity is

    dG=(C*t^(T-1)/F_u) dt.                               (2)

Since ord_s(dt)=-b-1 in characteristic zero,

    ord_s(dG)=j_s-1.                                    (3)

The source is nonzero, so G is nonconstant. A nonconstant meromorphic
function has either G=c+s^e*unit, e>=1, or G=s^-e*unit, e>=1. Its
differential has order e-1 or -e-1 respectively. Consequently:

    j_s>0  iff G is finite at s; then e_s(G)=j_s;
    j_s<0  iff G has a pole at s; then pole_s(G)=-j_s;
    j_s=0  is impossible.                               (4)

Thus an exact differential cannot have the leading simple pole predicted
by j_s=0. This is stronger than declaring its total residue zero.
The contribution to B_fin at a finite-value boundary point is j_s-1.

Proof of (2): along F=p, F_u du+F_t dt=0. Substitute du=-F_t dt/F_u in
dG=G_u du+G_t dt, and use the stipulated Jacobian convention. Equations
(3)--(4) follow from the first nonzero Laurent term. No Newton-Puiseux
coverage theorem or genus assumption is used. QED.

## 2. Exact radial transport, and the cover factor

For an adapter u=alpha+v*tau^-a, t=tau^b0, one has

    C_new=b0*C, T_new=b0*T-a,
    (F_new)_v=tau^-a*F_u(old).

On a fixed place of the final chart curve with ord_s(tau)=-c,

    -ord_s((F_new)_v)-c*T_new
      =-ord_s(F_u(old))-c*b0*T.                          (5)

This is literal preservation of (1) when BOTH sides use the same
valuation upstairs. It includes zero centers and repeated roots and is
independent of the sign of T_new. A coordinate slide leaves the identity
unchanged. Choosing a DIFFERENT coefficient root is not transport of the
same place and is not covered by (5).

If the chart curve maps to the original generic fibre with ramification
index ell at s, the signed order upstairs is ell times the signed order
downstairs. This follows by substituting a base uniformizer z=s^ell*unit
in a local expansion of G. For a finite-value point the DOWNSTAIRS budget
contribution is therefore

    j_s/ell - 1,                                        (6)

not (j_s-1)/ell. Summing over chart sheets without this correction and
without a coverage/multiplicity proof is invalid.

## 3. What a terminal positive contact actually sees

Assume a complete finite Laurent pair has

    F=h(u)t^(mD)+lower_t, G=k(u)t^(nD)+lower_t,
    D>0, 1<m<n,
    D*(n*h'*k-m*h*k')=C!=0,
    T=(m+n)D.                                         (7)

Every root alpha of h is SIMPLE, and k(alpha)!=0: evaluation of the
last polynomial identity at alpha gives D*n*h'(alpha)*k(alpha)=C.
Likewise roots of k are simple and disjoint from roots of h.

At s=1/t, multiply F-p by s^(mD). This is regular in (u,s), with
specialization h(u). At alpha its u derivative is a unit, so coefficient
recursion constructs a unique formal branch u(s)=alpha+O(s) of F=p.
In this branch,

    G=k(alpha)*s^(-nD)+higher_s,
    ord_s(F_u)=-mD,
    j_s=mD-(m+n)D=-nD.                                 (8)

Thus these terminal-contact places are POLES of G, not finite-value
ramification places. The same statement holds with F/G interchanged.
Any branch with t=infinity and finite u on F=p must reduce to a root of
h, so (8) exhausts exactly that local chart locus. It does not exhaust
u=infinity, other charts, or the original curve's whole boundary.
After a finite chart cover a pole remains a pole; it cannot descend to a
finite-value point. QED.

## 4. Exact consequence for the proposed global route

R10-03's theorem states that from any initially selected root there
EXISTS a path to (7), allowing an initial ROOT SWITCH and subsequent
selection of roots. Its proof explicitly replaces a bad root by a root
with positive defect. It is not a theorem following every chosen
normalization place of F=p.

Therefore it cannot, as stated, establish that every finite-value
boundary ramification place arrives in (8). Indeed such a place would
have positive j_s throughout a place-preserving chain by (4)--(6), while
(8) has negative j_s. A complete place-preserving positive-contact
coverage theorem WOULD imply B_fin=0, but its coverage premise is a new
mathematical obligation, not the existing existential termination theorem.

This is not a refutation of R10-03's stated boundary-to-contact theorem,
and it does not assert that an actual Keller counterexample exists. It
rules out the attempted inference from that theorem to the all-place
vanishing claimed as the remaining step in 06a/06b. Positive contact can
still be used to contradict the whole pair by another obstruction; the
present point is only that it is not an automatic enumeration of B_fin.

## 5. Frozen exact controls and next step

Predictions for check_boundary_different.py, before execution:

1. Direct substitution verifies the radial Jacobian, source exponent,
   and signed-order cancellation (5), including b0<=a.
2. At any simple root in (7), the complete generic-fibre recursion gives
   the pole order in (8), including after lower-row perturbations.
3. On the EXACT rational-mate controls
       P_b=x+x^(b+1)y, q_b=1/(b*x^b), b>=1,
   J(P_b,q_b)=1, but q_b is NOT a plane polynomial. The generic fibre is
   k[x,x^-1]. At x=infinity, q_b is finite with index b; at x=0 it has
   a pole of order b. Hence B_fin=b-1. These are not Keller-pair
   counterexamples, and b=1 retains an unramified missing finite point.
4. Actual polynomial automorphisms have zero B_fin and pass all source
   identities. They are positive controls, not nontrivial-corner states.

PIVOT: construct the integral-normalization differential module whose
length is exactly B_fin, so every boundary place is included without a
root-switching coverage assumption. Then attempt to prove that the
polynomial Hamiltonian derivation preserves that integral lattice.
