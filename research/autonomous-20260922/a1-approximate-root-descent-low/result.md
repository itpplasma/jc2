# Target-degree minimality and the approximate-root boundary

22 September 2026. Astra Low first attempt. AUTHOR-PROOF for the degree
lemma; OPEN for exact W16 integrality. No independent review or source
exclusion is claimed. Base read: c0543bc10febd93180a422ae7bdc968cfc4346c0.

## Exact task and surviving carrier

On the same-source W16 chart retain

    A=P(u^-q,u^n c-T), B=Q(u^-q,u^n c-T) in C[c,u],
    n=q+e, q,e>=1, Jac_(c,u)(A,B)=q kappa u^(e-1),
    C[A,B]=image(C[P,Q]), kappa != 0.

After reviewed divisible-degree target shears and generic linear source
normalization, let d=deg P=deg_c A, N=deg Q=deg_c B. The assigned residual
has neither d|N nor N|d; in particular both exceed one. The common face is
H^a,H^b, with a=d/g,b=N/g>=2 and g=gcd(d,N). The desired consumer is
integrality of u over literal C[A,B], followed by the reviewed retained
reciprocal contradiction. No chart-coordinate or root extraction is lawful
merely because H_ch is polynomial.

The contemplated implication was: complete coupled Jacobian equations
produce an all-orders approximate root which permits a polynomial target
automorphism strictly lowering d+N. The first obstruction is that such a
target degree reduction cannot occur for ANY existing pair in this residual.

## Degree lemma

Let F,G be nonconstant polynomials over C in any number of source variables.
Write d=deg F<N=deg G and assume neither degree divides the other. For every
polynomial automorphism Phi of the TWO-dimensional target, if D<=E are the
sorted degrees of Phi(F,G), then

    D>=d and E>=N.

The conclusion also holds for degree in one variable over any characteristic
zero coefficient field, with target automorphisms defined over that field.
Thus it applies directly to deg_c over C(u), as well as ordinary source
degree. Algebraic independence is not needed for this statement.

Proof. Use the Jung--van der Kulk normal form

    Phi=L_out o H_r o ... o H_1 o L_in,
    H_i(U,V)=(V, alpha_i U+p_i(V)), alpha_i!=0, deg p_i>=2,

where the two L are affine automorphisms and r may be zero. This form follows
from affine/elementary generation: factor an affine matrix outside the
triangular subgroup as upper-triangular times the coordinate swap times
upper-triangular, absorb triangular affine maps in adjacent elementary maps,
and remove any intermediate elementary factor of degree at most one.
The resulting alternating swaps and nonlinear triangular factors give the
displayed form, with affine factors left only at the ends. This uses a
theorem about Phi, NOT an automorphism assumption on (F,G).

Because d<N, after L_in the ordered degrees are (d,N), (N,d), or (N,N).
The first H sends (a,b) to (b,max(a,kb)), k>=2, unless a=kb.
For the three initial possibilities equality is impossible: in the only
potential case it would say N=kd. The result is a strictly increasing ordered
pair, except that initial (N,d) with kd<N becomes (d,N), also strictly
increasing. Both sorted entries are at least d,N respectively. Every later
H takes a strictly increasing pair a<b to (b,kb), since kb>a. Its two entries
can only increase. Finally, an invertible affine map of a pair of distinct
degrees a<b has sorted degrees (a,b) or (b,b), never smaller. If r=0 the
same affine argument applies directly. This proves the lemma.

Primary input: Stéphane Lamy, *A geometric proof of Jung's Theorem*, author's
[English translation](https://www.math.univ-toulouse.fr/~slamy/stock/jung_translation.pdf),
Theorems 1--2, PDF p. 1, read in this attempt. Only affine/elementary
generation is imported; the degree argument above is explicit. No novelty
claim is made for this elementary consequence.

Consequently an approximate-root argument cannot actually construct a
degree-lowering target automorphism at a surviving nondividing pair.
Proving that complete W16 data force one would already prove that this
residual is empty. It is an exclusion theorem in disguise, not a weaker
descent intermediate. This does not rule out another complexity invariant,
nonlinear source changes, monic elimination, or direct contradiction.

The genuine two-dimensional step here is the normal form for target plane
automorphisms. It supplies no Keller exclusion; it makes no inversion claim
for the three-dimensional control in docs/control-normalization.md. Even
the source may have any dimension in this lemma.

## Cheapest exact approximate-root falsifier

Use the reviewed same-source (8,12) control with

    Y=u^3 c-u^2,
    G=(u^-1-Y)^3 Y+u^-1-Y,
    A=G^2+Y, B=-G^3.

Here G is polynomial, G(c,0)=c, and

    G=c-2u^2+5cu^3+O(u^4).

In C(c)[[u]], the square root of A with constant coefficient c is unique.
Writing it as G+R and comparing (G+R)^2=G^2+Y gives

    R=-u^2/(2c)+u^3/2+O(u^4),
    sqrt(A)=c-(2+1/(2c))u^2+(5c+1/2)u^3+O(u^4).

Thus even the SECOND coefficient leaves C[c]; the all-orders lift exists
over the rational coefficient field but does not belong to C[c][[u]].
Equivalently the order-two equation is 2c R_2=-1. This independent
coefficient equation explains the denominator, without relying on a CAS
root routine. Meanwhile (-B)^(1/3)=G is exactly polynomial. Separate roots
of the two outputs therefore do not provide a common polynomial root.

The coupled discrepancy and determinant are

    B^2-A^3=-Y(3G^4+3G^2Y+Y^2)=3c^4 u^2+O(u^3),
    (Jac(A,B)/u)|_(u=0)=-6c^2.

These coefficients were independently checked by direct SymPy expansion,
differentiation and coefficient limits (Python exit 0). They concern an
exact control, not a bounded search for Keller pairs. The control does NOT
satisfy the exact constant normalized Jacobian; it refutes only deriving
root regularity from same-source geometry, composite degrees and common face.
The degree lemma nevertheless applies to its (8,12) degrees exactly.

For the reviewed arbitrary-jet controls, the base family has

    A_m=c(3cu-2), B_m=u^2 q_m(cu),
    Jac(A_m,B_m)/u=1-(m+1)(v(cu)/a)^m,
    v(k)=k^2(k-1), a=-4/27.

Its first failure has u-order 2m and nonzero coefficient
`-(m+1)(-c^2/a)^m`. Hence checking any fixed number of equations of a formal
recursion cannot certify exact-global-J, even with the same source surface.
The reviewed finite target postcomposition additionally gives degrees
(2D,3D) with arbitrarily large composite D, to which the degree lemma applies.
This statement reuses the existing scoped review; no new jet theorem is
claimed. Exact all-orders equations on ONE polynomial pair remain essential.

## AR46 boundary and precise Max handoff

AR46 already handles its nonsquare leading and complete even-Magnus sectors.
The normalized actual common leading powers are square in the quartic/sextic
case. Polynomiality of an auxiliary root cannot be inferred from the
reviewed even-sector result. Fifth/third formal-power terms and rational
coefficients at finite poles remain outside that producer. This attempt
does not reprove or weaken those results.

FIRST GAP: no proof that the exact global coupled Jacobian forces the
root-coefficient divisibilities at zeros of H, no proof that any resulting
root is polynomial in the literal outputs, and no direct monic identity for u.
The nondividing degree lemma shows why making a root into a target coordinate
of smaller degree would already be the missing exclusion.

NEXT DISTINCT ACTION for Astra Max: use the exact Laurent-unit identity
`Jac(Abar,Bbar)=q kappa u^(-q-1)` and all source support bounds to derive a
contradiction to the nondividing minimal pair, or a monic relation for u.
In a root approach, the first meaningful checkpoint is a divisibility
theorem at the zeros of H for ALL forced coefficients, with a proof that
the resulting object descends to literal C[A,B]. Mere formal existence over
C(c), an auxiliary polynomial in C[c,u], or strict improvement of contact
order does not pass. A different well-founded invariant must be specified
if target ordinary/c-degree is abandoned. No infinite source class was
removed and no complete-Keller countercontrol was constructed.

Loaded authoritative dossier: PLAN; W16-DEGREE-COVERAGE proof and scoped
review; W16-SOURCE-ADMISSION proof and scoped review; AR46 exact sector and
handoff; frontier-max arbitrary-jet proof and scoped review; mathematical
contract and three-dimensional control. The existing r16 fixed-weight note
already records that universal degree divisibility would prove JC2. The
new degree lemma sharpens the target-only obstruction, not that implication.
