# Literal discriminant horizontality and the stable-lattice equivalence

2026-09-16. Author: GPT-6 Astra Pro.
Status: AUTHOR PROOF, independent review pending. Universal H9/H10 OPEN.
Base main: 4e547206fa4cb54efb3dbe521851959da1bd8575.

This note turns 01's effective correction divisor into an exact stable-lattice criterion and supplies a discriminant-ideal theorem over literal coefficient rings, including nilpotents. It does not construct the missing stable full-rank module from the complete H6/U1 marks.

## 1. A finite connection forces a horizontal discriminant IDEAL

Let A be ANY commutative Q-algebra, possibly nonreduced and with zero divisors. Let R=A[q]. Let N be a commutative R-algebra, finite free of rank d, equipped with an A-linear derivation D satisfying D(q)=1 and D(N) subset N. Choose an actual R-basis b_1,...,b_d. These hypotheses are explicit; a finite module of possible mate coefficients is not automatically such an algebra.

Write

    D(b_j)=sum_i Gamma_ij b_i, Gamma in Mat_d(R),
    T_ij=Tr_(N/R)(b_i b_j), Delta=det(T).

**Theorem 1.** The following are identities in the LITERAL ring R:

    dT/dq=Gamma^T T+T Gamma,                              (1)
    dDelta/dq=2 tr(Gamma) Delta,                          (2)
    (Delta(q))=(Delta(0))*A[q].                          (3)

In particular, if Delta(0) is a unit of A, then Delta(q) is a unit of A[q] and N is finite etale over A[q]. No generic determinant, discriminant, free source coefficient, or nilpotent is inverted in proving (1)-(3).

### Proof of the trace and determinant equations

For b in N let M_b be its multiplication matrix. Apply the Leibniz rule to multiplication by b and the connection d/dq+Gamma on coordinate columns. It gives

    (d/dq)M_b+Gamma M_b-M_b Gamma=M_(Db).

The trace of a commutator over a commutative ring is zero. Consequently

    (d/dq)Tr(b)=Tr(Db).

Apply this to b_i b_j to obtain (1). Jacobi's adjugate formula for the derivative of a determinant is a polynomial matrix identity over every commutative ring. Together with T adj(T)=adj(T) T=Delta I and cyclicity of trace, it gives (2), without assuming T invertible or Delta a non-zero-divisor.

### Proof that a derivative-stable ideal comes from the base

More generally, if I is ANY ideal of A[q] with (d/dq)I subset I, then

    I=(I intersect A)*A[q].                              (4)

For f=a_n q^n+...+a_0 in I, its nth derivative is n! a_n. Since A is a Q-algebra, a_n belongs to I intersect A. Subtract a_n q^n from f and repeat by degree induction. Thus every coefficient belongs to I intersect A, proving (4). This proof remains valid when a_n is a nonzero zero divisor.

By (2), I=(Delta) is derivative-stable. Evaluation at q=0 gives the ideal (Delta(0)) in A; (4) shows that this is exactly I intersect A. Hence (3). If Delta(0) is a unit, (3) says that the discriminant ideal is the unit ideal. A finite locally free algebra has empty discriminant precisely when it is etale (Stacks Project, Lemma 49.3.1, tag 0BJF). QED.

The construction commutes with arbitrary base change A->A': the displayed basis, multiplication matrices, connection, traces, and identities all tensor to A'. Nothing is inferred merely from testing closed points. An unramified SINGLE sheet of a fibre is not enough to make the trace determinant of the ENTIRE finite algebra a unit.

## 2. Nilpotents show why the IDEAL formulation is necessary

Take A=Q[lambda]/(lambda^2) and

    N=A[q,u]/(u^2-1-lambda*q).

It is free of rank two with basis (1,u). Define

    D(q)=1, D(u)=lambda*u/2.

Indeed D(u^2-1-lambda*q)=lambda*u^2-lambda=0 in N. The connection and discriminant are

    Gamma=diag(0,lambda/2),
    Delta=4(1+lambda*q),
    Delta'=4lambda=2 tr(Gamma) Delta.

Thus Delta is NOT a constant polynomial. It is a unit, with inverse (1-lambda*q)/4, and its ideal is the constant unit ideal. Discarding lambda loses a real connection coefficient and a real discriminant derivative. A degree argument asserting that (2) forces polynomial constancy over an arbitrary A would be false.

The unit assumption in Theorem 1 also cannot be omitted. For

    A=Q[lambda], N=A[q,u]/(u^2-lambda), D(u)=0,

one has Delta=4lambda and a stable connection, but N is not etale along lambda=0. The discriminant ideal is horizontal and nonunit, exactly as (3) says. Such a base-supported defect cannot be discarded by passing to the fraction field of A.

These are algebra controls, not terminal Keller pairs. The R10 source-class fibre with ideal (lambda^2) is an additional independent reason that universal marked elimination must retain literal, possibly nonreduced, coefficient rings.

## 3. Exact equivalence on the original geometric generic fibre

Let k be algebraically closed of characteristic zero, L=k(X) the function field of a smooth projective connected curve, and q a nonconstant function. Let N be the integral closure of k[q] in L and D the unique extension of d/dq to L. Write D_fin for the finite different divisor of N/k[q].

**Theorem 2.** The following are equivalent:

(a) D_fin=0.
(b) D(N) subset N.
(c) There is a finite full-rank k[q]-submodule M of L with D(M) subset M.
(d) The corrected budget Bcorr of note 01 is zero, for any finite chart cover carrying its full source identity.

No claim is made that the original affine source algebra is finite over k[q].

### Proof: (a) implies (b) implies (c)

At a finite unramified place x, q-q(x) is a uniformizer; formal differentiation with respect to it preserves the completed local ring k[[q-q(x)]]. Therefore D preserves each unramified finite valuation ring. The integral closure N is the intersection of these valuation rings inside L, so (a) implies (b). N is finite free over the principal ideal domain k[q], of rank [L:k(q)]. Thus N itself gives (c).

### Proof: ramification contradicts EVERY finite full-rank stable lattice

Suppose a finite place x has ramification index e>1. Choose a rational local uniformizer s in L. Since M spans L over k(q), clearing denominators gives f=a(q)*s in M for some nonzero a in k[q]. Its valuation is

    v_x(f)=v=1+e*r, r>=0.

In the completion, choose a new uniformizer tau with q-q(x)=tau^e; this is possible in characteristic zero over an algebraically closed residue field by extracting an eth root of the leading unit. The leading term of f is c*tau^v, c!=0. Hence for EVERY integer n>=0,

    v_x(D^n f)=v-ne,
    leading coefficient = c*e^(-n)*product_(j=0)^(n-1)(v-je). (5)

Each factor v-je is nonzero because v is congruent to 1 modulo e. Higher terms of f cannot cancel this first surviving term. Thus these valuations tend to minus infinity.

On the other hand, a fixed finite set of generators of M gives a uniform lower bound on the valuations of ALL its elements: every polynomial in q is regular at this finite place. Stability would put every D^n f in M, contradicting that bound. Therefore (c) implies (a). This argument does not require M to be an algebra or to contain a chosen integral basis.

Finally note 01 proves that Bcorr is the degree of the EFFECTIVE divisor D_fin, so (a) is equivalent to (d). QED.

There is a second proof of (b) implies (a): over the field k, the trace discriminant of the integral basis is nonzero by separability. Theorem 1 forces its principal ideal to be a nonzero extended ideal from k, hence the unit ideal. The finite different therefore vanishes. The valuation proof above is retained because it works for an arbitrary full-rank module, not just the normalization algebra.

## 4. Exact local incompatible row, with its proper scope

At a ramified normalized place, q-q0=tau^e. A derivation extending d/dq must satisfy

    e*tau^(e-1)*D(tau)=1.                                (6)

If D(tau) were regular in the normalized local ring, reducing (6) modulo tau would give 0=1. Thus a nonzero different supplies an immediate incompatible NORMALIZATION-STABILITY row. This is a precise alternative-B type obstruction only AFTER a source argument constructs the required stable normalization/lattice. It is NOT by itself an incompatible row of the original marked U1 module.

For the model N=k[u], q=u^e, the connection in the integral basis (1,u,...,u^(e-1)) has diagonal entries j/(e*q). The trace is (e-1)/(2q), and the discriminant is a nonzero scalar times q^(e-1). Thus the source-adjusted correction budget, the different length e-1, the discriminant order e-1, and the pole in 2 tr(Gamma) are the SAME obstruction at that place. Formula (5) proves that changing to another finite full-rank lattice cannot remove it.

In the Astra-B rational-mate control P0=x*y^4, Q0=y^(-3)+3x*y^4, the generic fibre has q=3p+u^3. The normalization different has length two at u=0. The failed regular row is 3u^2 D(u)=1. This is consistent with polynomiality of one of the two source-frame derivations; the other frame component is not polynomial, and Q0 itself is not a polynomial. It is not a JC2 counterexample.

## 5. The missing implication is not hidden in the word source

For an actual polynomial Keller pair, on a generic P fibre the affine source algebra B is smooth and

    D=J(P,-)/kappa, D(Q)=1, D(B) subset B.

It contains the normalization N of k[Q] in its function field: elements integral over k[Q] are integral over B and B is normal. However, a polynomial source function can have a pole at a point added in Spec N. Consequently

    N subset B and D(B) subset B

DO NOT establish D(N) subset N. Nor do they make B a finite k[Q]-module. Finite-value boundary places are precisely where this distinction matters. The geometric correction formula of note 01 identifies their positive different contributions but does not make the distinction disappear.

Likewise a finite marked coefficient module in possible mates G is not automatically full rank in L, is not automatically closed under D, and is not automatically an algebra whose trace pairing equals the normalization trace. Each property is a separate construction obligation.

A literal family-level use of Theorem 1 must therefore supply an actual finite free algebra (or valid local finite-free models with compatible transitions), its multiplication and D matrices over the SAME coefficient ring, and a full-fibre unit discriminant certificate. Passing to a generic basis, replacing the source module by its fraction-field span, or testing only reduced geometric fibres does not supply those data.

## 6. Downstream statement that is now proved, versus the open producer

The completed implication is

    complete place accounting
      -> Bcorr=deg D_fin=deg(discriminant)>=d-1;

    finite full-rank D-stable lattice
      <=> Bcorr=0
      -> generic Q-degree one
      -> all four polynomial inverse identities for a Keller pair.

In literal finite-free families, the positive global constraint is

    D-stability -> (Delta(q))=(Delta(0)) A[q],

with nilpotents retained. This excludes a proposed stable model whose actual discriminant ideal has a genuinely q-dependent component. Such exclusion may be consumed as a concrete source-incidence test ONLY after that model has been constructed from the exact marked source.

Still OPEN: derive the stable full-rank model, or the strict upper bound Bcorr<1, uniformly from the COMPLETE terminal H6/U1/Keller marks. No universal A/B/C incompatibility, H9 saturation, or H10 source nonmembership is promoted by this note.

## Checking and provenance

The elementary matrix, ideal, and valuation proofs above are given in full. The finite-free discriminant/etale equivalence is Stacks Project, Lemma 49.3.1 (tag 0BJF); trace discriminants of separable field extensions are described in Section 9.20 (tag 0BIE). Note 01 records the Riemann-Hurwitz and norm foundations.

Repository foundations: R10/01-h9-global-defect/005 for literal nilpotent discipline; R11 Astra-B/00e and 01 for the correction and rational-mate control; R11 core/06a for the stable-lattice target. The characterization of stable lattices is independently reconstructed here and is not claimed as a new replacement for prior equivalent R10 criteria.

Checker: check_place_fibre.py, 215 exact assertions for notes 01-02, including independent rational differential/divisor calculations, tame local connection matrices, the two nilpotent/base-discriminant controls and all chart corrections. Independent review, repository-wide gate and Lean verification are NOT claimed.
