# Actual-boundary derivation lattices: compatible ledger and first gap

Status: first-pass mathematical packet; independent review required. No source exclusion or parent promotion.

## Frontier and carrier

Use the contract notation R=C[P,Q] subset S=C[x,y], K=Frac(R), L=Frac(S), A the integral closure of R in L, X=Spec(S) open in Y=Spec(A). Assume the original polynomial pair has J(P,Q)=kappa nonzero constant. All primes below are the actual missing height-one primes of this one Y; no Kummer field replaces L. Let v_i be normalized order at such a prime, e_i the ramification index over its image curve. The reviewed common-frame and all-chart results supply the complete boundary and A subset S; they do not give A=S.

Question: do the simultaneous pole lattices of the two target derivations, together with commutation, force an impossible global compatibility? Result: their exact intersection has an already existing source-specific realization. This calculation identifies a missing additional relation; it does not prove that every abstract boundary ledger comes from a Keller source.

## Calculation at every actual missing prime

At the generic point the normal surface is smooth. Choose a uniformizer t and a separating residue parameter z; after completion and a compatible coefficient field the local ring is O=l[[t]], with l finite separable over C(z). The derivation partial_z extends uniquely to l and partial_t kills l. These are continuous derivations with partial_z(t)=0. All valuations and matrices below can equivalently be calculated in an etale neighborhood of the generic point. Write subscripts for these derivatives and set

    M = [[P_t, P_z], [Q_t, Q_z]],  Delta=P_t Q_z-P_z Q_t.

The exact lifted derivations on L, extended continuously here, are

    delta_P = (Q_z partial_t - Q_t partial_z)/Delta,
    delta_Q = (-P_z partial_t + P_t partial_z)/Delta.                 (1)

Thus their individual pole orders are given exactly by the negative parts of the minimum valuations of their two displayed coefficients. This retains cancellations in the actual P,Q rather than treating leading valuations as equalities.

There is at least one unit among P_z,Q_z: the finite map takes the prime dominantly to an image curve, whose characteristic-zero residue map is separable, so P and Q cannot both have constant residues. Also

    v_i(Delta)=e_i-1.                                                (2)

Here is the local justification of (2), without imposing any preservation of A. At the generic point of the target curve choose its equation s and a separating tangential function r. Their differential determinant relative to P,Q is a unit. On the source, s=t^e u with u a unit; r_z is a unit and r_t is regular. Thus s_t r_z-s_z r_t has order e-1, since the first term has leading coefficient e u r_z and the second has order at least e. Coordinate changes by units preserve the order. All residue extensions are separable; e is not a residue degree or a chart-cover degree.

Consequently M has Smith exponents (0,e_i-1). Each lifted derivation has pole order at most e_i-1, and when e_i>1 at least one has that exact pole order. When e_i=1 both preserve this DVR, even though it is a missing prime. Missing does not mean ramified.

For coefficients (a,b) in the completed fraction field, put D=a delta_P+b delta_Q. Its exact regularity lattice is

    Lambda_i = {(a,b): D(O) subset O}
             = M O^2
             = {(a,b): Q_z a-P_z b in Delta O,
                       -Q_t a+P_t b in Delta O}.                    (3)

In particular Lambda_i is contained in O^2 and O^2/Lambda_i has length e_i-1. These are conditions on pairs of coefficients, not separate upper bounds on two poles. More generally the coefficient lattice for D having both vector coefficients in t^n O is t^n Lambda_i. The matrices, and not just their Smith exponents, carry the dependence on the actual source.

A transparent adapted version is available after a constant invertible linear recombination of P,Q that makes Q_z a unit. Set the formal residue coordinate z=Q, using a coefficient field containing C(Q), and write P=H(t,z). Then

    delta_P=H_t^(-1) partial_t,
    delta_Q=partial_z-(H_z/H_t) partial_t,
    Lambda_i={(a,b) in O^2: a-H_z b in H_t O}.                       (4)

This recombination preserves literal R and only changes the constant target basis. Formula (1) remains the formula for the original pair. It is not an assumption that the image curve is a coordinate line.

## Commutator and volume

The commutator vanishes exactly. It annihilates P,Q and hence K, and a K-derivation of the finite separable extension L is zero. Formula (4) also checks this directly: with A0=1/H_t and B0=-H_z/H_t, the partial_t coefficient of the bracket is

    A0 (B0)_t - (A0)_z - B0 (A0)_t = 0,

by H_tz=H_zt. There is no additional scalar differential equation here.

The unchanged source supplies

    dP wedge dQ = kappa dx wedge dy = Delta dt wedge dz.             (5)

Thus dx wedge dy has order e_i-1 at the actual missing prime. Its apparent positive order is compatible with poles of x or y. It has order zero on every source divisor. Both derivations preserve this rational volume: their contractions with it are dQ/kappa and -dP/kappa, which are closed. Divergence gives no independent constraint beyond (1) and (5).

## Exact simultaneous global intersection

Define, inside A^2,

    G = {(a,b): (a delta_P+b delta_Q)(A) subset A}.

This is the image of the finite A-module Der_C(A) under D -> (D(P),D(Q)). It is injective by separability, and its extension to L is L^2. Finiteness follows from finite presentation of Omega_A/C and Der_C(A)=Hom_A(Omega_A/C,A). It follows that G is also finite over R. This is a module of coefficient pairs, not a stable module of functions containing a reciprocal.

There is the precise codimension-one intersection formula

    G = A^2 intersect (intersection over all height-one p of Lambda_p), (6)

with local lattices interpreted before completion or contracted from the faithfully flat completions. To prove the nontrivial direction, if D preserves every A_p, then D(h) lies in every A_p for h in A, and normality gives intersection_p A_p=A. Conversely a derivation of A preserves each localization. Thus singular points of codimension two do not create a missing condition in this particular extension test.

On primes lying in X, the inverse Jacobian matrix is regular and invertible, so Lambda_p=A_p^2. Consequently only the complete set of actual missing primes contributes a condition in (6). The divisorial determinant of G has order e_i-1 at each missing prime and zero at every other height-one prime. This need not be a principal ideal; no triviality of a determinant line is asserted.

This is a source-specific global compatibility, but a compatible one: G already exists for the actual A. Its Lie bracket is also automatic, since derivations preserving A are closed under bracket. For D_a,D_b in G the coefficient pair of their bracket is

    (D_a(b_1)-D_b(a_1), D_a(b_2)-D_b(a_2)).

Commutation of delta_P,delta_Q is exactly what gives this formula. It does not place the two constant coefficient pairs (1,0),(0,1) in G. Requiring that would insert the unjustified preservation of A.

## Exact local control and its failed source adapter

For any integer e>=1 take L=C(t,z), P=t^e, Q=z, and rational source coordinates

    x=t^(-1), y=t^(e+1) z.

Then dx wedge dy=-t^(e-1) dt wedge dz, and J_xy(P,Q)=-e is constant. Here

    delta_P=(1/e)t^(1-e) partial_t, delta_Q=partial_z,
    Lambda= t^(e-1)O direct-sum O.

These derivations commute and preserve the same exact-J volume, while x has a pole. This verifies consistency of all local rows, including e=1 with no derivation pole. It is deliberately NOT an original polynomial Keller pair: expressed in x,y, P=x^(-e) and Q=x^(e+1)y, so P has a pole at the retained line x=0. In this control C[t,z] is the finite normalization of C[t^e,z], but C[x,y] is not its source open. Therefore it cannot refute an obstruction that uses the actual global source inclusion. It only refutes a contradiction inferred from the displayed local identities alone.

## First missing relation and handoff

The calculations supply the full first-order lattice, its commutator, and its actual cross-prime intersection. They do not supply a reason why the existing G or its divisorial determinant is impossible for an A with the original open X=Spec C[x,y]. The precise next obligation is an additional source-global restriction on this same G (or the embedding A subset S) that is not already forced by formulas (1)-(6). For example, a proof that the constant target basis belongs to G would need a new preservation argument; finite normalization, commutation, and determinant orders do not provide it. No assertion that this example is the only possible next route is intended.

Non-claims: no construction of a hypothetical Keller counterexample; no proof of A=S; no integrality of a retained reciprocal; no cross-prime numerical obstruction; no claim that arbitrary local ledgers glue to a plane source. The packet returns a compatible source-specific ledger and the exact first missing relation, pending independent review.

Evidence: direct inverse-matrix computation; separable derivation uniqueness; valuation proof of (2); normal-domain intersection proof of (6); exact rational control. The reviewed same-source normalization, common-frame, and retained-pole inputs delimit the carrier. No external literature theorem is imported beyond those reviewed inputs, and no finite experiment is used as universal proof.
