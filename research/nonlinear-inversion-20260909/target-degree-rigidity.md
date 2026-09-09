# Nonlinear inversion I: target degree rigidity and the binomial repair obstruction

9 September 2026. Assignment first read at `ff7d4ac93a0f66d486f10416083c0a2cb6afd41e`;
mathematical input and isolated-branch base:
`70cd00cdb9e1348a14fad21e1fde99325f58e4a8`.
Branch: `research/nonlinear-inversion-20260909-astra`.

**AUTHOR PROOFS, independent review pending. ORIGINAL JC2 REMAINS OPEN.**
This file belongs to the independent nonlinear-inversion lane. It does not
change the shared dashboard or promote a result into the shared proof graph.
The proofs below delimit entire classes of attempted operations, not just a
finite list of experiments. No historical novelty claim is made.

## 1. An obstruction for EVERY polynomial target automorphism

For positive integers m,n define

    wt(r)=m, wt(s)=n,
    deg_w H = max { mi+nj : coefficient of r^i s^j in H is nonzero }.

A coordinate polynomial means a component of an actual polynomial
automorphism of C[r,s], not a polynomial merely having a prospective Keller
mate. The following argument never assumes that the original Keller map is
an automorphism.

### Lemma W: a nonintegral weight ratio gives a unique pure leading monomial

Suppose m does not divide n and n does not divide m. Every coordinate
polynomial H has weighted initial form either c r^a or c s^b, with c nonzero
and a,b positive integers (only the relevant exponent is used).

Proof. Exchange r,s if necessary so that m>n. The only imported structural
input is Jung's generation theorem for polynomial automorphisms of C^2:
affine maps and triangular maps generate that group. It applies to the
chosen target automorphism, whose polynomial inverse is a hypothesis.

Here is the normal-form reduction and the weighted calculation. Let E be
the subgroup (r,s) -> (a r+p(s), b s+c), ab!=0, let A be the affine group,
and let S=A intersect E. Combine consecutive factors from the same group
and absorb S factors into their neighbors. A non-affine automorphism can
then be written

    a_out o e_k o tau o e_(k-1) o ... o tau o e_1 o a_in,       (W1)

where tau(r,s)=(s,r), each e_i belongs to E and has deg p_i>=2, and the
end factors are affine. To obtain this form, each intervening affine map
outside S is in S tau S: this is the elementary two-by-two matrix
factorization with nonzero lower-left entry; translations are in S.
Absorb these S factors into the adjacent triangular factors. Their degrees
remain at least two. Affine automorphisms need no such factorization.

Write (R0,S0)=a_in(r,s). If S0 has a nonzero r coefficient, its weighted
initial monomial is a multiple of r, and deg_w R0<=m=deg_w S0. Therefore
after e_1 the first component has a pure r initial monomial and weight
(deg p_1)m, strictly larger than the weight m of the second component.

If S0 has no r term, its s coefficient is nonzero, and R0 must have a
nonzero r coefficient. The two weights are m,n. In the first component
a R0+p_1(S0), the competing highest weights are m and (deg p_1)n.
They cannot be equal: m/n is not an integer. The leading monomial is
therefore a pure power of r or s, and its weight is strictly greater than
n, the weight of the second component. This also proves that each component
after this first step has a unique pure initial monomial.

At every subsequent step tau makes the larger component the input to p_i.
Its power of degree at least two strictly dominates the other component.
The new components again have distinct weights and unique pure initial
monomials. Finally, an affine combination of components of unequal weight
has the leading monomial of the higher-weight component whenever its
coefficient is nonzero, and otherwise that of the lower-weight component.
An invertible affine row cannot have both coefficients zero. In the wholly
affine case, unequal original weights give the assertion immediately. QED.

### Theorem T: arbitrary target changes cannot lower the degree pair

Let P,Q be any nonconstant polynomials with deg P=m and deg Q=n, where
neither degree divides the other. For every polynomial automorphism
alpha=(H,K) of the TARGET plane,

    deg H(P,Q) = deg_w H,
    deg K(P,Q) = deg_w K,                              (T1)

and hence

    max(deg H(P,Q),deg K(P,Q)) >= max(m,n),
    min(deg H(P,Q),deg K(P,Q)) >= min(m,n),
    deg H(P,Q)+deg K(P,Q) >= m+n.                       (T2)

No Jacobian assumption is necessary for this obstruction.

Proof. The unique weighted initial monomial supplied by Lemma W evaluates
to a nonzero scalar times a power of the highest homogeneous part of P or
Q. Every other term has strictly smaller weighted degree, hence evaluates
to a polynomial of strictly smaller total degree. This proves (T1).

Every nonconstant target polynomial has weight at least min(m,n). Suppose,
after an exchange, that m>n. If both H and K had weight below m, neither
could involve r, so both would belong to C[s]. They could not be the two
components of an automorphism. At least one weight is consequently at
least m. The three inequalities follow. QED.

This is stronger than observing that one elementary shear has no degree
cancellation. It includes every finite composition of arbitrary polynomial
target automorphisms, including compositions whose intermediate degrees
increase. Their final composite is again alpha, so (T2) still applies.
It excludes a strict decrease of either component of the sorted degree
pair, and in particular a decrease of their sum or maximum. It does NOT
exclude changes measured by a different complexity, or source changes.

## 2. All lower-weight repairs of the cancelling binomial still fail

The new shared-leading-term input at the base revision identifies a
binomial with both reduced exponents greater than one. The elementary
observation that its gradient vanishes at zero can be strengthened: moving
that critical point by adding lower-weight terms never removes the entire
critical scheme.

### Theorem C: exact critical length

Let a,b>=2, put wt(r)=a and wt(s)=b, and take an arbitrary polynomial

    H(r,s)=r^b-s^a+L(r,s),       deg_w L<ab.             (C1)

Then

    dim_C C[r,s]/(H_r,H_s) = (a-1)(b-1) > 0.           (C2)

In particular H has a critical point in C^2. There is no polynomial K
with J(H,K) a nonzero constant, and therefore H is not a coordinate.
The same assertion holds with arbitrary nonzero coefficients on r^b,s^a.
Coprimality of a,b is unnecessary for this theorem.

Proof. After scaling the two derivatives separately, write

    f=H_r/b=r^(b-1)+terms of weight <ab-a,
    g=-H_s/a=s^(a-1)+terms of weight <ab-b.

Successive reductions by these equations lower the positive integer
weight. The residue classes of r^i s^j with 0<=i<b-1 and 0<=j<a-1
therefore span the quotient.

For independence, suppose a nonzero linear combination B of those rectangle
monomials equals U f+V g. Choose such a representation minimizing
D=max(deg_w U+ab-a, deg_w V+ab-b). If its highest parts cancel, then

    in_w(U) r^(b-1) + in_w(V) s^(a-1) = 0.

The two monomials are relatively prime, so for some weighted homogeneous W
we have in_w(U)=W s^(a-1), in_w(V)=-W r^(b-1).
Replacing (U,V) by (U-Wg,V+Wf) preserves U f+V g and strictly lowers D,
a contradiction. If the highest parts do not cancel, their sum is in the
monomial ideal (r^(b-1),s^(a-1)). But the highest part of B consists only
of rectangle monomials. These vector spaces have zero intersection.
This contradiction proves independence and the exact dimension (C2).

The quotient is a nonzero finite-dimensional commutative C-algebra. A
maximal ideal gives a finite field extension of C, hence C itself, and
therefore a point where H_r=H_s=0. At that point J(H,K)=0 for every
polynomial K. Nonzero leading coefficients are absorbed in the derivative
normalizations; nothing else in the proof changes. QED.

Thus the attempted repair

    cancelling binomial -> add lower weighted terms -> complete to an
    invertible polynomial target change

fails for every choice of the lower terms. The obstruction is an exact
positive-length algebra, not a search that failed to find good coefficients.
Adding higher-weight terms is outside (C1), but does not evade Theorem T
when the proposed FINAL target change is an actual automorphism lowering
the original total degree pair.

## 3. The valid decreasing step, and exactly where it stops

For a Keller pair let J(P,Q)=kappa!=0, m=deg P, n=deg Q. If n=k m and
m+n>2, there is a unique nonzero c such that

    Q_n=c P_m^k,                                       (R1)

where subscripts denote highest homogeneous parts. The explicit step

    E(r,s)=(r,s-c r^k),       E^(-1)(r,s)=(r,s+c r^k)    (R2)

retains kappa and strictly lowers deg P+deg Q. The symmetric step applies
when m is a multiple of n. Equality m=n uses k=1, an affine shear.

Proof. The highest-degree part of the Jacobian identity gives
J(P_m,Q_n)=0. Contract this differential relation with the Euler vector
field to get

    m P_m dQ_n - n Q_n dP_m = 0.

When n=k m it says d(Q_n/P_m^k)=0 in C(x,y). A rational function with both
partial derivatives zero is constant in characteristic zero, giving (R1).
Both compositions of the maps in (R2) are the identity, and det JE=1.
The highest term of Q is canceled, so its degree falls. Neither resulting
component can be constant because their Jacobian is still kappa. QED.

This is a reconstructed standard reduction, not new unrestricted progress.
An implementation can perform it without guessing inverses, maintain the
product of the explicit target changes, and stop after finitely many strict
integer decreases. If it reaches an affine pair, affine inversion and the
stored changes give all four polynomial inverse identities.

The only non-affine stopping case for this particular reducer has neither
component degree dividing the other. Theorem T proves that replacing its
next elementary TARGET step by an arbitrarily complicated polynomial target
automorphism cannot lower the sorted degree pair either. A universally
successful continuation must change what information or complexity it uses,
or exploit source changes; merely enlarging the target automorphism search
space cannot provide that descent.

## 4. Source changes are genuinely outside this obstruction

To check scope explicitly, put

    P0=x^2+y^3,   Q0=x^3+y^2,
    beta(x,y)=(x+y^2,y),   beta^(-1)(x,y)=(x-y^2,y).

For F=(P0,Q0) o beta the component degrees are (4,6). Theorem T says no
polynomial TARGET automorphism can lower their degree sum 10. Nevertheless
F o beta^(-1)=(P0,Q0) has degrees (3,3) and sum 6. These are exact
polynomial identities. This control is NOT Keller:
J(P0,Q0)=4xy-9x^2y^2. It refutes only an illicit extension of Theorem T
to source operations; it supplies no JC2 counterexample.

For any legitimate two-sided reduction F_new=L o F o R, with explicitly
invertible polynomial L,R, a two-sided inverse G_new transports as

    G = R o G_new o L.

Indeed G o F=R o G_new o F_new o R^(-1)=id and
F o G=L^(-1) o F_new o G_new o L=id. Their two components are the four
required identities. No formal or localized substitution is used here.

## 5. First obstruction and attempted repair

Attempt: use the shared binomial cancellation to build a more powerful
polynomial target step when reduced exponents a,b both exceed one.
Repair 1: add arbitrary lower-weight terms. Theorem C refutes it, with
critical length (a-1)(b-1).
Repair 2: use any polynomial target automorphism, permitting temporary
increases of degree. Theorem T refutes a final decrease of the degree sum
or either component of the sorted pair.

OPEN: a Keller-specific argument excluding the nondivisible stopping case;
an explicit SOURCE or mixed polynomial operation with a genuinely
well-founded decreasing complexity; or a different all-degree inverse
cancellation mechanism. No existence theorem for one of those is claimed.
The companion jet note treats the second attempted mechanism and its
polynomial-versus-formal failure directly.

## 6. Primary-source provenance and dependency boundary

Imported theorem only: affine and triangular automorphisms generate
Aut(C^2). Checked in S. Friedland and J. Milnor, *Dynamical properties of
plane polynomial automorphisms*, Ergodic Theory Dynam. Systems 9 (1989),
67-99, printed p.68 (Theorem of Jung); p.73 contains the triangular/swap
normal-form passage. Publisher DOI: https://doi.org/10.1017/S014338570000482X
Primary-paper scan read at:
https://deserti.perso.math.cnrs.fr/biblio/FriedlandMilnor_dynamicalpropertiesofplanepolynomialautomorphisms.pdf
Printed pp.68,69,73 were also visually checked. The imported theorem is
applied ONLY to alpha with a polynomial inverse, never to a Keller map
whose invertibility is the target. The weighted induction and critical-algebra
proof here are independently derived; neither is asserted to be a theorem
number in that paper. No external proof prose or implementation is copied.

The input revision's Chau adapter motivated the attempted binomial repair;
none of the proofs above uses its geometry or imports Chau as a premise.
Kaliman source pages for the global team are returned separately. No result
here depends on the relative-module, braid, or normalization arguments.
