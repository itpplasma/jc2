# Finite-image pivot, fallback audit, and all four inverse identities

2026-09-16. AUTHOR-PROOF for the scoped statements below; independent review
pending. Terminal result: NOT OBTAINED. No contradiction for an arbitrary
polynomial Keller nonautomorphism is claimed.

## 1. What a required positive exit can map to

Use the actual finite boundary-image divisor d from the Hamiltonian packet;
this subsection requires that d contain EVERY noncontracted finite boundary
image under consideration. That premise is not replaced by an arbitrary
reduced d, as in the negative control of note 04.

Let E be a finite-image component with m_E=a_E and c_E>=2. Note 03 supplies a
neighbor B with a_B-m_B>0. Since B meets g^*(0), m_B>=0, hence a_B>0.
There are the following possibilities for phi(B):

* A finite curve is impossible for this positive exit. At its generic point
  d is reduced and vanishes once, so note 02 gives m_B=a_B.
* A curve at target infinity is also impossible. Such a curve is one of the
  two boundary rulings in P1 x P1. The other coordinate is nonconstant on B,
  and the horizontal/pole calculation in note 02 gives a_B=-b<0.
* Consequently B is CONTRACTED by phi to a point. That point may be finite
  (then it is on d=0), or at target infinity.

This is a genuine scoped configuration exclusion: a selected component with
c_E>=2 cannot have only noncontracted boundary neighbors. It does not exclude
the contracted neighbors.

Similarly every zero-label component is contracted to a point at infinity:
it cannot be horizontal for either coordinate, cannot map onto a finite curve
by (D3), and cannot be contracted to a finite point by (D2). This locates the
zero-label separators in the actual mapping diagram, not just in the tree.

The explicit minimal family in note 04 realizes the INFINITY-contracted type,
with a_B=ell-1>0 and g|B nonconstant. Thus even a contracted component essential
to the g-pencil cannot be erased merely because phi contracts it.

For the arbitrary hypothetical Keller map, neither the finite contracted type
nor the infinity contracted type has been excluded here. The affine finite
normalization has no intersection pairing that would decide this. No finite
classification of their multiplicities has been derived.

## 2. Torus fallback: native ramification survives boundary resolution

Keep the R14-P2/01 notation and ALL its hypotheses, especially the same translated
pair and the actual algebraization of the terminal angular lift. Its auxiliary
normalization Baux in Eaux=L(Yhat) has a ramified prime over every native
component of

    Delta_mix=Q^m-Lambda P^n.

The full index is

    (rho/d_ang)*D0/gcd(D0,Ec)>1.

Here d_ang denotes the angular subfield index, not the polynomial d used in G.
The mixed divisor has no component in PQ=0, so its generic points belong to
U_tor=D(PQ) in the ORIGINAL source. U_tor must not itself be renamed a torus.

A boundary-only modification X'->X is the identity on U. Normalization in a
fixed finite field extension commutes with restriction to this open. Thus its
DVRs and the displayed ramification indices on U_tor are unchanged. In
particular Baux|U_tor is NOT etale.

It follows that a claimed finite etale globalization over the target torus
whose pullback has this same auxiliary field must additionally contradict or
eliminate these actual native ramified primes. Properness at infinity alone,
or replacing a model by its resolution, cannot do so. No such elimination was
proved in this run. We therefore do not apply the nonabelian-passport consumer
as if its finite-etale premise had been supplied.

This is not an impossibility theorem for a proof via globalization: a valid
source-specific argument forcing that premise would indeed give contradiction.
It is a precise rejection of the unproved step 'boundary resolution makes the
known auxiliary cover etale'.

## 3. Rational-eigenfunction fallback: exact reviewed scope

Optional input read for this pivot: R12-05 at
5145e27f1709dce3d523189c653d9203278d06d1,
r12/05-review-sol-no-global-eigenfunction/01-clean-theorem.md, completely.
Theorem 4.1 concerns the SAME irreducibly translated P0=P-alpha,Q0=Q-beta and

    V0=m P0 D_P+n Q0 D_Q.

Under its terminal degree/Wronskian/embedding hypotheses it excludes Y in L*
with BOTH

    V0(Y)=-(H/D)Y,
    iota(Y)=c*tau^H*(1+O(tau)), c in C*.

Original-field rationality would suffice: target-field rationality is not
required. But neither G nor the Hamiltonian perturbation potential in R11 is
such a Y. The first integrates X_G, not V0; the latter is a different polynomial
entering a conformal-Hamiltonian identity.

Changing the boundary model leaves the ORIGINAL function field L unchanged.
For an algebraic auxiliary element, controlling some indices at infinity does
not by itself establish membership in L; the native mixed-prime ramification
above remains. No normalized Y in L was constructed. The reviewed theorem is
retained at its exact scope, not invoked without its missing hypothesis.

## 4. Degree one implies FOUR polynomial inverse identities

This is the banked consumer, reproduced explicitly rather than counted as a new
terminal producer. Assume now, and only in this section, that mu=1.

First show C[x,y] intersect C(P,Q)=C[P,Q]. Write a rational target function as
A(r,s)/B(r,s) in coprime form. If h is an irreducible factor of a nonconstant B,
then h(P,Q) is a nonconstant polynomial and has an irreducible divisor C on A2.
Because F is etale and quasi-finite, C maps dominantly to h=0: its image cannot
have dimension zero, and its closure is contained in the irreducible target
curve h=0. Thus A(P,Q) has order zero on C, while B(P,Q) has strictly positive
order. The rational function cannot be regular on the source. Hence B is
constant whenever A(P,Q)/B(P,Q) belongs to C[x,y]. This proves the intersection
identity without assuming properness or finite degree-one normalization maps.

Since mu=1, x,y lie in C(P,Q). The intersection identity supplies polynomials
A0(r,s),B0(r,s) with

    A0(P(x,y),Q(x,y))=x,                               (Inv1)
    B0(P(x,y),Q(x,y))=y.                               (Inv2)

The substitution C[r,s]->C[x,y], r->P,s->Q, is injective by algebraic
independence. Substitute P,Q into P(A0(r,s),B0(r,s))-r and use (Inv1)-(Inv2):
the result is zero. Injectivity gives

    P(A0(r,s),B0(r,s))=r.                              (Inv3)

The identical argument for Q gives

    Q(A0(r,s),B0(r,s))=s.                              (Inv4)

All four identities are polynomial identities. The checker tests them separately
on P=x+y^2, Q=y+(x+y^2)^3, A0=r-(s-r^3)^2, B0=s-r^3.
It does not pretend that this calibration proves mu=1 for an arbitrary pair.

## 5. Exact stopping status, not a renamed globalization claim

The six requested attacks have been pursued as follows: the model is fixed;
both pole divisors and the original differential frame were used; every
zero-fibre corner index was computed; positive exits were restricted to
contracted components; the torus and eigenfunction fallbacks were checked at
their actual native-field scope; and every generic-fibre puncture, including
unramified missing points, is retained by the canonical-label dictionary.

What was NOT accomplished is elimination of the contracted finite-image
attachments needed by a hypothetical counterexample, or production of an
original-field normalized eigenfunction. The numerical lower-bound route in
its broad form has an explicit reduced minimal-resolution falsifier. There is
no JC2 proof, JC2 counterexample, degree-one theorem for arbitrary Keller pairs,
full boundary classification, or formal terminal closure in this branch.
