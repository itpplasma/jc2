# Full-source finite projection and its exact conductor

27 September 2026. AUTHOR RECONSTRUCTION / INCOMPLETE CLOSURE ATTEMPT.
Independent mathematical review pending. This is NOT a proof of W16 or JC2.
Read base: ab7b7ce7d9456d0eb761c5d26e4024b98d16513c.
Consumer: W16_SCOPE_ASSEMBLY. Universal target: U3.
Existing owner: W16_GLOBAL/algebra/global-obstruction-descent.

## 0. What this attempt accomplishes and does not accomplish

The preceding primitive-projection packet identifies a sufficient divisor
balance condition. Here the whole polynomial source, rather than a selected
chart, supplies a finite normalization and its complete conductor. All source
degrees are allowed. The conductor calculation and conditional inverse suffix
are proved below; their classical setting is explicitly credited in section 8.

The attempted closing step was stability of this conductor under the two
Keller derivations. That step is NOT proved. In fact, at the full Keller scope
it is equivalent to the desired inverse conclusion. Replacing the original
goal by this statement is not a solution or a softer theorem. No R/B terminal,
actual hypothetical counterexample, or new universal source class is excluded.
No graph/queue change, AI-agent launch, or independent review is asserted.

## 1. One generic source frame gives an actual finite normalization

Start with an arbitrary P,Q in C[x,y] with J(P,Q)=kappa in C*. Make an
invertible linear SOURCE coordinate change (t,s) and, if necessary, multiply
P by a nonzero constant so that P(t,s) is monic in s, of degree d>=1. This
is always possible: choose the s-direction away from the zeros of the highest
homogeneous part of P. Both changes have explicit polynomial inverses and the
Keller constant stays nonzero. Re-express the SAME map and transport any final
inverse through these changes; do not claim they stabilize an unaltered literal
embedding. Below P,Q,kappa denote the transformed objects.

Set

    S=C[t,s], R=C[P,Q], T=C[t,P], B=R[t]=T[Q],
    L=Frac S, K=Frac R, K0=Frac T.

Here B is an intermediate commutative ring, NOT the Keller-lift image called B
in docs/target.md; this local notation does not change the repository target.
It can equivalently be called B_proj throughout.

The map C[t,U] -> S, U |-> P(t,s), is injective, and

    S = T[s] = C[t,U,s]/(P(t,s)-U).

In particular S is finite free over T, with basis 1,s,...,s^(d-1), and
[L:K0]=d. Since T subset B subset S and S=T[s], the SAME monic equation
also makes S a finite B-module. This does NOT make B or S finite over R.
No integrality of t over R has been obtained or assumed.

For completeness, B and S have the same fraction field. Over k=C(t),
polynomial Luroth gives k(P,Q)=k(h) with h in k[s] and P=p(h), Q=q(h).
The derivative h_s divides both P_s and Q_s. The full equation

    P_t Q_s - P_s Q_t = kappa

makes these two derivatives coprime in k[s]. Characteristic zero then forces
h_s in k*, hence deg_s h=1. Thus k(P,Q)=k(s), or

    Frac B = L.                                      (1)

The polynomial form of Luroth used here follows from ordinary Luroth by
choosing its parameter to have its pole at the unique place below s=infinity:
P has no finite pole, so that place has no finite preimage, and the parameter
is polynomial in s. This is also the usual plane adapter for Formanek's
field-of-fractions theorem; it is not a new general theorem.

S is the normalization of B in L. Indeed it is integral over B and normal;
any element of L integral over B is also integral over S and hence lies in S.
This normalization is different from A, the finite normalization of R in L.
Nothing identifies A with S when the original F is not yet known to be finite.

## 2. The exact primitive relation, with the correct coefficient ring

Since Q is integral over the normal ring T, its monic minimal polynomial over
K0 has coefficients in T. Write it as

    H(t,U,V) in C[t,U,V], monic in V.

By (1), Q generates L over K0, so deg_V H=d. Its specialization at U=P,V=Q
vanishes, and B is C[t,U,V]/(H), free of rank d over T. The kernel of
C[t,U,V] -> S is exactly (H). Regard H also as a primitive polynomial in t
over C[U,V]. Then

    deg_t H = [L:K] = mu.

The integer d=[L:K0] is NOT mu, and no inequality between them is assumed.
Put

    Delta=H_t(t,P,Q).

Separability and minimality give Delta!=0. Differentiate the COMPLETE relation
in the two original source directions t,s. Elimination using kappa yields

    H_V(t,P,Q) = Delta*P_s/kappa,
    H_U(t,P,Q) = -Delta*Q_s/kappa.                    (2)

No division by P_s at its zeros is required for these polynomial identities.
The chosen primitive relation is monic in V, not generally in t.

## 3. Trace-dual calculation of the entire conductor

For a full T-lattice O in L, write

    O^vee={z in L: Tr_(L/K0)(z O) subset T}.

If O=T[a] is free with monic separable minimal polynomial f, the standard
monogenic trace-dual formula is

    O^vee = f'(a)^(-1) O.                             (3)

One direct justification is the coefficient functional lambda on O extracting
the coefficient of a^(d-1). The identity
Tr(z/f'(a))=lambda(z), for deg_a z<d, follows by partial fractions at the
separable roots (equivalently the residue at infinity). The pairing
lambda(a^i a^j) is perfect over T: its matrix has zeros when i+j<d-1 and ones
on the anti-diagonal, hence determinant +/-1. Thus (3) is an equality of
whole T-lattices, not just a generic-field identity. Finite freeness also gives
the double-dual identity O=(O^vee)^vee.

Apply (3) to BOTH monogenic T-algebras S=T[s] and B=T[Q]:

    S^vee=P_s^(-1)S,
    B^vee=H_V(t,P,Q)^(-1)B.                           (4)

Define the actual conductor

    c=(B:S)={a in L: a S subset B}.

For a in L, the double-dual identity and BS=S give

    a S subset B
    iff Tr(a S B^vee) subset T
    iff Tr((a/H_V) S) subset T
    iff a/H_V in S^vee.

Consequently

    c = (H_V/P_s) S = (Delta/kappa) S = Delta S.       (5)

The middle equality is in L; equation (2) proves that its ratio is a polynomial
on the ENTIRE source. This computes the actual conductor, including every
component and multiplicity, rather than a selected divisor or a localization.
In particular Delta*S is contained in B. The factor P_s need not be a unit.

## 4. The conditional closure has a completely explicit proof

The two polynomial Keller derivations are

    D_P=(Q_s/kappa) partial_t-(Q_t/kappa) partial_s,
    D_Q=-(P_s/kappa) partial_t+(P_t/kappa) partial_s.

They preserve S, act as target partial derivatives on R, and span all source
derivations as an S-module. In particular

    partial_t=P_t D_P+Q_t D_Q,
    partial_s=P_s D_P+Q_s D_Q.                         (6)

Suppose, as a SEPARATE hypothesis, the conductor is stable under both:

    D_P(c) subset c, D_Q(c) subset c.                 (STAB)

Because c=Delta S and these derivations preserve S, this is exactly

    Delta divides D_P(Delta),
    Delta divides D_Q(Delta)                          (7)

in S. Equation (6) then makes Delta divide both ordinary partial derivatives.
A nonconstant polynomial in characteristic zero has a nonzero partial of
strictly smaller total degree, which it cannot divide. Therefore Delta is a
nonzero constant.

By (5), c=S, so S=B=R[t]. Also

    H_t(t,P,Q)=Delta in C*.

The kernel statement in section 2 implies H divides H_t-Delta as a polynomial
in t,U,V. Since the latter has smaller t-degree, it is zero. Hence

    H(t,U,V)=Delta*t+G(U,V), t=-G(P,Q)/Delta in R.

Combining t in R with S=R[t] gives S=R. Taking the inverse images of both
source coordinates under the coordinate-ring isomorphism gives both left and
right polynomial inverse compositions. Finally transport through the linear
source and scalar target changes from section 1. No rational or formal inverse
is substituted for the required polynomial one.

Conversely, an automorphism has R=S, so B=S and c=S is stable. Thus under the
full unchanged Keller hypotheses, (STAB) is EQUIVALENT to invertibility.
This explicitly records the hardness of the unproved producer; it is not a
completion percentage or a proof of (STAB).

## 5. Where the attempted automatic-stability argument fails

D_P and D_Q preserve R and S. They do not thereby preserve the intermediate
ring B=R[t]. Their action on its extra generator is

    D_P(t)=Q_s/kappa, D_Q(t)=-P_s/kappa,

and these polynomials have not been proved to belong to B. What DOES follow
from (2), for every b in B, is only

    Delta*D_P(b) in B, Delta*D_Q(b) in B.               (8)

Indeed Delta*D_P(t)=-H_U and Delta*D_Q(t)=-H_V are in B, and the target
coefficients differentiate inside R. Equation (8) is a denominator-cleared
identity. Cancelling Delta in B is not justified when B is nonnormal.

Similarly Delta*D_P(c) subset c and Delta*D_Q(c) subset c are automatic but
do not by themselves establish (STAB). A proof that silently cancels this conductor
factor assumes exactly the extension across its zero divisor that is missing.
Neither the finite T-module construction nor its perfect trace pairing repairs
this cancellation. The prior retained-reciprocal stable-module no-go is not
being reused: this packet never puts 1/t into a finite literal-R module.

## 6. Exact plane normalization control for the invalid cancellation

The following is NOT a Keller pair; it tests only the automatic-normalization
or local-etaleness inference. It is stated as an all-integer family so that no
sample-based universalization is needed.

For k>=1 put

    P=s^2, Q=t+s^(2k+1)-s, kappa_control=-2s,
    f=s^(2k)-1, B_k=C[t,s^2,s*f] subset S=C[t,s].

Then S is its finite birational normalization, with

    H=(V-t)^2-U*(U^k-1)^2,
    H_V/P_s=f, H_t=-2s*f,
    (B_k:S)=f*S.                                      (9)

The conductor equality also has an elementary check. Write every polynomial
uniquely as a(t,s^2)+s*b(t,s^2). Membership in B_k says (U^k-1) divides b.
Requiring both a+s*b and s*(a+s*b) to belong to B_k forces U^k-1 to divide
both a and b, since U and U^k-1 are coprime. This is exactly f-divisibility.

The normalization map Spec S -> Spec B_k is unramified everywhere: dt is
already present and the identity

    ((2k+1)/2)*s^(2k-1)*(2s) - ((2k+1)*s^(2k)-1) = 1

shows that d(s^2) and d(s^(2k+1)-s) generate ds. Thus even finite birational
UNRAMIFIED normalization of a plane polynomial source need not have unit or
derivation-stable conductor.

On the open s!=0, the two-output map (P,Q) is etale. The target derivations
there satisfy, exactly,

    D_P(f)=k*s^(2k-2), D_Q(f)=0.                       (10)

The first expression is not divisible by f. All conductor components are in
this etale open, so the failure occurs at etale points, not at the discarded
critical line s=0. Explicitly (t,s)=(a,zeta) and (a,-zeta), zeta^(2k)=1,
have the same (t,P,Q); these are normalization identifications, not ambient
source singularities. The source is the entire A2 for the normalization
statement, but (P,Q) fails the global Keller condition on s=0. No counterexample
to a theorem retaining the global constant-Jacobian hypothesis is claimed.

## 7. Validation and current mathematical outcome

The accompanying verifier checks resultant signs, full source derivatives,
trace-dual perfect pairings with an independent companion-matrix trace oracle,
all-degree formula specializations, both polynomial inverse compositions on
positive controls, and the exact conductor membership characterization on
negative controls. Finite computations are corroboration, not a universal
proof or independent review. The algebraic arguments above supply their stated
quantifiers.

There is NO proof in this packet that every actual Keller pair obeys (STAB),
that some primitive projection satisfies divisor balance, or that either W16
terminal is impossible. The completed construction removes the need to assume
finiteness of S over its chosen primitive projection and calculates its whole
conductor. It does not produce the missing conductor stability. No new actual
source exclusion and no W16/JC2 closure is claimed.

## 8. Classical context and exact read scope

Eloise Hamann, Algebraic observations on the Jacobian conjecture,
Journal of Algebra 265 (2003), 539-561, DOI 10.1016/S0021-8693(03)00226-6.
The primary publisher abstract explicitly describes arranging S integral over
C[x,P,Q], common fraction fields, and a conductor principal in S. The abstract,
not the full article, was read. No novelty is claimed for that strategy or for
conductor principality. Sections 1-4 reconstruct the exact H_t-generator and
conditional suffix without importing an uninspected proof from the article.
https://www.sciencedirect.com/science/article/pii/S0021869303002266

The Stacks Project, Section 49.9, The different (tag 0BTC), gives the standard
trace/dualizing-module context. The precise monogenic lattice formula needed
here is proved directly in section 3.
https://stacks.math.columbia.edu/tag/0BTC

The preceding repository source is the primitive-projection-divisor-20260927
packet at the read base, blob 2d8fe9d7e73ab37fb6decc963c2693407f11cdec.
That packet's A3 example and BGV import are not premises of the present proof.

## 9. Continuation: specialization at EVERY source line

This continuation uses the full Keller identity on the entire source. It is
not a generic-only assertion and has no bound on the source degrees. Keep the
monic source frame and notation of sections 1-3. For c in C, write

    p_c(s)=P(c,s), q_c(s)=Q(c,s), H_c(U,V)=H(c,U,V),
    S_c=C[s], B_c=B/(t-c)B, Delta_c(s)=Delta(c,s).

THEOREM. For EVERY c in C, not merely outside an exceptional finite set:

(a) C(p_c,q_c)=C(s), and H_c is the irreducible monic-V relation of q_c
    over C[p_c], of V-degree d.
(b) The natural map B_c -> S_c is injective and identifies B_c with
    C[p_c,q_c]. Its finite birational normalization is S_c.
(c) Its complete conductor is (B_c:S_c)=Delta_c S_c. In particular
    Delta_c is a NONZERO polynomial for every c.
(d) The module S/B is torsion-free, hence flat, over C[t]. No source line
    t=c is an irreducible component of the conductor divisor V(Delta).

Proof. Restrict the complete Jacobian equation to t=c:

    P_t(c,s) q_c'(s)-p_c'(s) Q_t(c,s)=kappa.

Thus p_c' and q_c' are relatively prime in C[s]. Polynomial Luroth, with
exactly the polynomial-parameter justification of section 1, writes
C(p_c,q_c)=C(h) with p_c=a(h), q_c=b(h). Then h' divides both derivatives,
so h' is a nonzero constant and C(h)=C(s). Since p_c is monic of the same
degree d at every c, [C(s):C(p_c)]=d. Therefore q_c has minimal degree d
over C(p_c). The polynomial H_c is monic of V-degree d and annihilates q_c,
so it equals this minimal polynomial. This proves (a) and the kernel
assertion (b), including the absence of nilpotent or extra fibre components.

Apply the monogenic trace-dual proof of section 3 over C[p_c], to the two
free rank-d rings C[s] and C[p_c,q_c]. Their conductor is

    H_{c,V}(p_c,q_c)/p_c' * C[s].

The polynomial identities (2), specialized at c, identify the ratio with
Delta_c/kappa. Neither p_c' nor H_{c,V}(p_c,q_c) is zero: the former follows
from d>=1 and characteristic zero; the latter from minimality and separability
in (a). Hence Delta_c!=0, proving (c) even at special source lines.
This proves conductor base change here from the explicit trace calculation;
no general assertion that conductors always commute with base change is used.

Finally, if (t-c)z belongs to B for z in S, its image in B_c maps to zero in
S_c. Injectivity in (b) implies (t-c)z belongs to (t-c)B. Cancellation in S
then gives z in B. Thus S/B has no (t-c)-torsion for any c. Every nonzero
polynomial in C[t] factors into such linear factors, so S/B is torsion-free.
Over the PID C[t], torsion-free modules are flat. The nonvanishing of every
Delta_c means that no t-c divides Delta. This proves (d). QED.

This addresses the source-line test without assuming that a generic result
extends to exceptional lines. It does NOT make B_c normal: an immersed
polynomial affine line can have self-intersections in its plane image.
For the control in section 6, every specialization is primitive and has
nonzero conductor f=s^(2k)-1, while

    S/B_k = s * (C[t,U]/(U^k-1))

as a C[t]-module, free of rank k. Thus the asserted flatness and all-line
primitivity do not, alone, remove the conductor. The complete map in that
control still has Jacobian -2s, not a nonzero constant.

The necessity of the full derivative-coprimality input is also concrete.
For the weaker family P=s^2, Q=t*s, put B'=C[t,s^2,t*s]. Its relation is
V^2-t^2 U, its normalization is S, and its conductor is t*S. The class of s
in S/B' is nonzero but is killed by t. At c=0, the relation specializes to
V^2, so B'_0 -> C[s] is NOT injective and q_0 is no longer primitive.
The source Jacobian is -2s^2. This control violates the Keller hypothesis
and checks the exact point of its use in (a), rather than refuting the theorem.

Remaining implication: (a)-(d) do not prove that the finite birational
curve normalization is an isomorphism on any source line, that Delta is a
unit, or that its ideal is stable under the two Keller derivations. No
normality of B_c, monicity of Delta in s, or finiteness of S/B over C[t] is
assumed. The universal W16 closure is still absent. This continuation adds
an all-line source constraint and an exact specialization theorem, not an
excluded R/B class or an independent proof of JC2.
