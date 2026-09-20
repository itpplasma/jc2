# E continuation: all-strata logarithmic lifting and a genuine finite-boundary connection

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: classical lifting theorem with a
source-specific application; no priority claim. Initial read
`d931db59d0e6f8209f43dffd4a28344cbc346efd`; previous new packet commit
`a178a084c366f2a36897d580b9ef475e8918a4ab`.

## 1. What gap is addressed

The live E14/E15 reviews leave global lifting outside the first-visible
transverse sector unresolved. We replace that coordinate-dependent adapter
by finite-normalization and tame-DVR arguments. They require NO regular
source coordinate at a missing prime, NO key-polynomial termination, and
NO assertion that a boundary component equals its normalization.

The result applies to ALL finite missing divisors, including unramified
ones, both-polar and constant-residue strata, and their singular points and
intersections. It also constructs an undivided delta-connection on the full
finite pole lattice. It does NOT extend across q=infinity or prove a
bounded correction there. Those are separate statements.

## 2. Source and quantified theorem

Let R=C[P,Q] subset B=C[x,y], J(P,Q)=1, L=Frac B, K=Frac R. Let A be the
integral closure of R in L, X=Spec A, and retain the actual open immersion
U=Spec B into X. Write M=X minus U for the reduced missing set. Let
D=pi(M) be the complete nonproper-value locus. If D is nonempty let Delta
be a reduced equation, retaining images of missing unramified primes.

Define

    Der_R(-log D)={theta in Der_C(R):theta(Delta) in Delta*R}.

For theta=u(P,Q)*partial_P+v(P,Q)*partial_Q its UNIQUE field lift is

    theta_tilde=u(P,Q)*D0+v(P,Q)*Dq,
    D0=Q_y*partial_x-Q_x*partial_y,
    Dq=-P_y*partial_x+P_x*partial_y.

Both fields are polynomial. Thus theta_tilde(B) subset B regardless of
whether theta is logarithmic; that alone says nothing about A or M.

**Theorem LS.** The following are equivalent:

(a) theta belongs to Der_R(-log D).
(b) theta_tilde preserves A and the ideal of EVERY missing prime in A.
(c) theta_tilde preserves A and the radical ideal I_M.

When these conditions hold, theta_tilde preserves every integer valuation
lattice at each missing prime; its symbolic powers; the trace codifferent
A^vee; I_M^(-1); and the ordinary fractional product

    Mcal=I_M^(-1)*(A^vee)^2.                             (2.1)

No reflexive-hull equality is tacitly substituted for the ordinary product.
The same stability holds for its reflexive hull. Moreover

    A subset Mcal subset B,

and Mcal is a finite R-module consisting of original source polynomials.
Its local order is 1-2e at every missing prime of ramification e, and zero
at every retained height-one prime.

For D empty the assertions about M are omitted and every field lifts to A;
this is the finite-etale situation, not the intended hypothetical branch.

## 3. A tame local lifting lemma, including residue fields

Let O be the target DVR at a height-one prime (h), and S be a DVR of A
above it, with ramification e and finite separable residue extension.
Suppose theta(O) subset O and theta(h) in h*O. Then the field lift preserves
S and its maximal ideal, and for every integer n,

    theta_tilde(s^n*S) subset s^n*S.                   (3.1)

Here s is any uniformizer of S, and negative n are allowed.

Proof. Complete and take a finite unramified extension sufficient to split
the finite residue extension and the leading tame unit. The derivation
extends to an unramified extension: differentiating a separable integral
equation divides only by its unit derivative. It extends continuously to
the completion because theta(h) is in (h). After absorbing an e-th root of
a unit into a uniformizer, the ramified factor has h=s^e. The coefficient
extension needed for the residue of that root is finite; the remaining
root is obtained by the formal characteristic-zero recursion.

Now

    theta_tilde(s)/s=theta(h)/(e*h)                    (3.2)

is integral. Differentiating coefficients in the unramified ring is
integral too. Leibniz gives (3.1), including negative n. Membership in the
original DVR descends because completion and the unramified extension are
faithfully flat, and the field derivation is unique in a finite separable
extension. A change of uniformizer multiplies s by a unit and changes
(3.2) by a regular logarithmic derivative, not its valuation conclusion.

If e=1 and theta(h) is NOT in (h), the unramified extension still gives a
regular derivation, but it need not preserve the prime. This distinction
is essential for unramified MISSING points.

This proof uses no expansion of x or y. In particular both may be polar,
and their leading residues may be constant. The branch residue field is
never replaced by C: all of its embeddings occur in the unramified split
calculation. We make no assertion that the branch curve is normal globally.

## 4. Globalization on the actual normal surface

For theta logarithmic along reduced Delta, it is logarithmic along each
irreducible factor h: reduce theta(Delta) modulo h and cancel the product
of the other factors. Thus the local lemma applies at every height-one
prime above D, including retained primes there.

Every ramified height-one prime of A is missing because pi is etale on U.
Outside D the finite morphism is etale, so all derivations lift regularly
there. Therefore theta_tilde(a) belongs to A_E for every height-one prime
E of A, for every a in A. Normality gives

    A=intersection_(height E=1) A_E inside L,

hence theta_tilde(A) subset A. This statement is GLOBAL, including the
singular points of X. Codimension-two intersections do not create extra
poles of an element already regular in every height-one localization.

For a missing prime E with ideal p_E, the local lemma and normality imply
that theta_tilde(p_E) subset p_E: an element of A lies in p_E exactly when
it has positive E-valuation. All symbolic powers follow the same way.
Intersections of these preserved prime ideals are preserved.

For completeness M has no isolated components. If z were an isolated
missing point, take a neighborhood W in normal X meeting no other missing
component. The source coordinates x,y on W minus {z} extend across z by
normal codimension-two extension. Their defining equations give a map
W->A2, whose composition with U->X equals the inclusion on a dense open
and therefore on W, since X is separated. This puts z in U, a contradiction.
Thus I_M is the intersection of its missing height-one prime ideals.

Conversely suppose theta_tilde preserves A and each p_E. It then
preserves the local maximal ideal at E. For h defining its image D_i,
write h=s^e*w with w a unit in A_E. The local derivation sends h into
s^e*A_E. Since theta(h) is in K and v_E|K=e*v_(h), this means
v_(h)(theta(h))>=1. Hence h divides theta(h) in R. Every factor of Delta
is the image of some missing E, so theta is logarithmic along Delta.

If only I_M is assumed preserved, localize at E. The other minimal primes
become units, so (I_M)_E is the maximal ideal at E. The same argument proves
(c)=>(a). This proves all three equivalences without a hidden smoothness
or source-direction condition.

## 5. Codifferent, ordinary products, and original-polynomial membership

Field trace commutes with the lifted derivation: extend to a normal closure
and use uniqueness of algebraic derivation extension to commute with each
embedding. For z in A^vee and a in A,

    Tr(theta_tilde(z)*a)
      =theta(Tr(z*a))-Tr(z*theta_tilde(a)) in R.

So A^vee is preserved. If z*I_M subset A, then for b in I_M,

    theta_tilde(z)*b=theta_tilde(z*b)-z*theta_tilde(b) in A,

so I_M^(-1) is preserved. Leibniz preserves their ORDINARY product Mcal.
Taking all height-one valuation constraints also proves stability of its
reflexive hull, without identifying it globally with that product.

The tame different has order e-1. At a missing DVR,

    (A^vee)_E=s^(1-e)A_E, (I_M^(-1))_E=s^(-1)A_E,
    Mcal_E=s^(1-2e)A_E.                                (5.1)

At a retained DVR etaleness gives e=1, and I_M is the unit ideal, so all
three modules are A_E. In fact their restrictions to all of U are O_U.
Every global element of Mcal therefore restricts to a regular function on
U=Spec B, proving Mcal subset B. This is actual polynomial membership,
not a rational-source substitute. A subset A^vee since traces of integral
elements are integral over normal R; also A subset I_M^(-1). Hence
A subset Mcal. Finiteness follows from finiteness of the fractional ideals
over Noetherian A and finiteness of A over R.

The e in (5.1) does not count residue degrees. Those are retained in every
base-localized length and split-point count. No assertion e>=2 is made for
missing primes.

## 6. An UNDIVIDED connection, constructed without dividing Delta_Q on the source

Now make the legal initial target choice so Delta(t,q) is monic in q and
has no vertical component; take k=C(t). Let N=A tensor_C[t] k and
M_k=Mcal tensor_C[t] k. The curve Spec N is normal, hence Dedekind.
After localization all the modules in (5.1) are invertible fractional
ideals, so the exact finite pole bound at every missing point is 1-2e_b.
There is no residual codimension-two ambiguity on this curve.

In k[q] choose u,v with

    u*Delta+v*Delta_q=1.

Let c be the degree-less-than-Delta representative of -Delta_t/Delta_q
mod Delta. Define the target derivation

    theta_c=partial_t+c(t,q)*partial_q.

It satisfies theta_c(Delta)=b(t,q)*Delta for some b in k[q]. A single
nonzero s(t) clears the coefficients of c and b. Thus s(t)*theta_c is a
polynomial target logarithmic derivation, and Theorem LS applies. Dividing
by s(t) AFTER base localization gives a genuine delta-lift

    V_c=D0+c(P,Q)*Dq,
    V_c(N) subset N, V_c(M_k) subset M_k.                (6.1)

This divides only by a BASE scalar, not by Delta_q(P,Q), which might vanish
on retained sheets. Equivalently theta_c is a k[q]-linear combination of
Delta_q*partial_t-Delta_t*partial_q, Delta*partial_t, and
Delta*partial_q. The latter two are also logarithmic and covered by LS.
Therefore (6.1) is not inferred by the invalid division of one stable
Hamiltonian. It is constructed from the full logarithmic module.

For differential residues the correct operator is the density connection

    nabla_c(f)=V_c(f)+c_q*f,
    L_(V_c)(f*dq)=nabla_c(f)*dq.                        (6.2)

Since c_q is in k[q], (6.2) preserves M_k. It induces precisely the extended
delta on the residues at every finite missing point: V_c is logarithmic
there, and Lie differentiation of a Laurent differential differentiates
its residue coefficient. Finite conjugate residues and their traces are
all retained. Algebraically,

    nabla_c(f)=D0(f)+Dq(c*f).                           (6.3)

This supplies actual normalized finite-boundary transport on original
source functions, rather than only a denominator-cleared value-algebra
operator. It says NOTHING yet about the infinity conditions
v_p(f)>=2m_p+1 or the permitted correction bound v_p(a)>=m_p+1.

## 7. Controls and exact scope limits

The ramified local model h=s^e verifies (3.2) for EVERY e>=1; negative
valuation powers are explicitly covered by Leibniz. At a missing e=1 point,
partial_h is regular but not tangent, verifying necessity of the complete
nonproper divisor rather than only the branch divisor.

For a singular-boundary control take

    R=C[t,q], A=R[y]/(y^2-q^2+t^3), M=(y),
    theta=2t*partial_t+3q*partial_q.

A is a normal domain: the hypersurface is irreducible, Cohen--Macaulay,
and its singular locus is only the origin. Its missing reduced curve
A/(y)=C[t,q]/(q^2-t^3) is NOT its normalization C[w]. Nevertheless

    theta(q^2-t^3)=6(q^2-t^3), theta_tilde(y)=3y,

so every asserted ideal stability holds at the cusp and the surface
singularity. The open y!=0 is etale over its target, but is not the
original polynomial plane. This is a control, not a Keller counterexample.

Both mandatory odd-n families admit (6.1)--(6.3). For y^2=q^n+q+t,
1+(n*q^(n-1)+1)c=b*(q^n+q+t), hence V_c(y)=b*y/2: all finite pole
lattices are preserved, while the complete bounded obstruction of note 01
is nonzero. For y^2=q^n+t, c=q/(n*t), V_c(y)=y/(2*t), and the generic
compact lift exists. Its base pole t=0 is NOT removed by the construction.
These controls show why finite normalized stability is not bounded repair.

## 8. Primary literature and review contract

Classical comparison: Rolf Kallstrom, *Liftable derivations for generically
separably algebraic morphisms of schemes*, arXiv:math/0604559v3
(21 July 2007), Theorem 2.2.1, especially (L2)--(L3), printed page 2;
published Trans. AMS, DOI 10.1090/S0002-9947-08-04534-0.
Primary PDF: https://arxiv.org/pdf/math/0604559
The primary theorem page was read in parsed text and visually inspected in
this continuation. It characterizes liftability along finite tame maps by
tangency to the reduced discriminant. The residue extensions are algebraic
because pi is finite. Our source is normal, the target is regular, and the
field has characteristic zero, so the theorem's hypotheses apply.

The COMPLETE missing boundary can be larger than that discriminant. Its
unramified components require the additional tangency check proved in
Sections 3--4; it is not permissible to identify the two loci. The local
proof above and ideal/trace arguments give the claimed source application
without invoking a claim that every boundary curve is an affine line.

Luna obligations: reconstruct the tame lemma without assuming constant
residue fields; verify height-one globalization at all finite singularities;
check necessity for e=1; check ordinary versus reflexive products and Mcal
subset B; verify (6.1) by clearing BASE denominators rather than dividing
Delta_q on B; check the density term in (6.2), and reconstruct the cusp and
both hyperelliptic controls. No gate, CAS or independent review is claimed.

Proposed parent change: replace the first-visible-sector-only adapter for
finite E14/E15 transport by LS if this proof passes. Do not mark the
infinity-filtration or polarized bounded-equation parent closed. This file
is not an independent review of E14/E15 and makes no universal E conclusion.
